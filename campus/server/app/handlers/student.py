from fastapi import Depends, HTTPException, Form, UploadFile
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from typing import Annotated

from app.schemas.college import CreateStudent
from app.dependencies.get_db import DbSession
from app.dependencies.user import require_roles
from app.models import User, Course, Student, File
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole
from app.utils.file import validate_file, upload_file, delete_file

password_hash = PasswordHash.recommended()

def list_students(
    db:DbSession,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
    students = db.scalars(select(Student).options(
      joinedload(Student.user)
        .load_only(User.name, User.email, User.is_active)
          .joinedload(User.avatar_file)
            .load_only(File.url),
      joinedload(Student.course).load_only(Course.name)
    ).where(
      Student.college_id == user.college_id
    )).all()

    return { 
      "success": True, 
      "message": "Students fetched successfully!",
      "data": students
    }
  except Exception as exc:
    db.rollback()
    handle_exception(exc)

async def create_student(
  db:DbSession,
  form: Annotated[CreateStudent, Form()],
  avatar: UploadFile | None = None,
  user: User = Depends(require_roles(UserRole.Owner, UserRole.Teacher))
):
  uploaded = None
  try:
    if form.password != form.confirm_password:
      raise HTTPException(
        status_code=400,
        detail="Password do not match!"
      )

    course = db.scalar(
      select(Course).where(
        Course.id == form.course_id, 
        Course.college_id == user.college_id
      )
    )
    if course is None:
      raise HTTPException(status_code=404, detail="Course not found!")

    if db.scalar(select(User).where(User.email == form.email)):
      raise HTTPException(status_code=409, detail="User already exist!")

    if db.scalar(select(Student).where(Student.roll_number == form.roll_number)):
      raise HTTPException(status_code=409, detail="Employee ID already exist!")

    file=None
    if avatar:
      file = await validate_file(avatar, "Avatar")
      uploaded = await upload_file(file["content"], f"campus/teachers")
      avatar_file = File(
        public_id=uploaded["public_id"],
        resource_type=uploaded["resource_type"],
        url=uploaded["secure_url"]
      )

    newUser = User(
      name=form.name,
      email=form.email,
      password_hash=password_hash.hash(form.password),
      college_id=user.college_id,
      role=UserRole.Student,
      avatar_file=avatar_file
    )

    student = Student(
      roll_number=form.roll_number,
      semester=form.semester,
      course_id=form.course_id,
      college_id=user.college_id,
      user=newUser
    )

    db.add(student)
    db.commit()
    
    return { 
      "success": True, 
      "message": "Student created successfully!",
    }
  except Exception as exc:
    db.rollback()
    try:
      await delete_file(uploaded["public_id"], uploaded["resource_type"])
    except:
      print("Avatar cleanup failed")
    handle_exception(exc)
