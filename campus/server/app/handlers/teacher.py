from fastapi import Depends, HTTPException, Form, UploadFile
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from typing import Annotated

from app.schemas.college import CreateTeacher
from app.dependencies.get_db import DbSession
from app.dependencies.user import require_roles
from app.models import User, Department, Teacher, File
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole
from app.utils.file import validate_file, upload_file, delete_file

password_hash = PasswordHash.recommended()

def list_teachers(
    db:DbSession,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
    teachers = db.scalars(select(Teacher).options(
      joinedload(Teacher.user)
        .load_only(User.name, User.email, User.is_active)
          .joinedload(User.avatar_file)
            .load_only(File.url),
      joinedload(Teacher.department).load_only(Department.name)
    ).where(
      Teacher.college_id == user.college_id
    )).all()

    return { 
      "success": True, 
      "message": "Teachers fetched successfully!",
      "data": teachers
    }
  except Exception as exc:
    db.rollback()
    handle_exception(exc)

async def create_teacher(
    db:DbSession,
    form: Annotated[CreateTeacher, Form()],
    avatar: UploadFile | None = None,
    user: User = Depends(require_roles(UserRole.Owner))
):
  try:
    if form.password != form.confirm_password:
      raise HTTPException(
        status_code=400,
        detail="Password do not match!"
      )

    department = db.scalar(
      select(Department).where(
        Department.id == form.department_id, 
        Department.college_id == user.college_id
      )
    )
    if department is None:
      raise HTTPException(
        status_code=404,
        detail="Department not found!"
      )

    if db.scalar(select(User).where(User.email == form.email)):
      raise HTTPException(status_code=409, detail="User already exist!")

    if db.scalar(select(Teacher).where(Teacher.employee_id == form.employee_id)):
      raise HTTPException(status_code=409, detail="Employee ID already exist!")

    uploaded = None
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
      role=UserRole.Teacher,
      avatar_file=avatar_file
    )

    teacher = Teacher(
      employee_id=form.employee_id,
      designation=form.designation,
      department_id=form.department_id,
      college_id=user.college_id,
      user=newUser,
    )

    db.add(teacher)
    db.commit()
    
    return { 
      "success": True, 
      "message": "Teacher created successfully!",
    }
  except Exception as exc:
    db.rollback()
    try:
      await delete_file(uploaded["public_id"], uploaded["resource_type"])
    except:
      print("Avatar cleanup failed")
    handle_exception(exc)
