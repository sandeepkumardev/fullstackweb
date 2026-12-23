from fastapi import Depends, HTTPException
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import joinedload

from app.schemas.college import CreateStudent
from app.dependencies.get_db import DbSession
from app.dependencies.user import require_roles
from app.models import User, Course, Student, File
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole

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

def create_student(
  db:DbSession,
  body: CreateStudent,
  user: User = Depends(require_roles(UserRole.Owner, UserRole.Teacher))
):
  try:
    if body.password != body.confirm_password:
      raise HTTPException(
        status_code=400,
        detail="Password do not match!"
      )

    course = db.scalar(
      select(Course).where(
        Course.id == body.course_id, 
        Course.college_id == user.college_id
      )
    )
    if course is None:
      raise HTTPException(
        status_code=404,
        detail="Course not found!"
      )

    hashedPassword = password_hash.hash(body.password)
    
    newUser = User(
      name=body.name,
      email=body.email,
      password_hash=hashedPassword,
      college_id=user.college_id,
      role=UserRole.Student
    )

    db.add(newUser)
    db.flush()

    student = Student(
      roll_number=body.roll_number,
      semester=body.semester,
      user_id=newUser.id,
      course_id=body.course_id,
      college_id=user.college_id
    )

    db.add(student)
    db.commit()
    
    return { 
      "success": True, 
      "message": "Student created successfully!",
      "data": student
    }
  except Exception as exc:
    db.rollback()
    handle_exception(exc)
