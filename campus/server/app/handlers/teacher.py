from fastapi import Depends, HTTPException
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import joinedload

from app.schemas.college import CreateTeacher
from app.dependencies.get_db import DbSession
from app.dependencies.user import require_roles
from app.models import User, Department, Teacher
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole

password_hash = PasswordHash.recommended()

def list_teachers(
    db:DbSession,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
    teachers = db.scalars(select(Teacher).options(
      joinedload(Teacher.user).load_only(User.name, User.avatar, User.email, User.is_active),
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

def create_teacher(
    db:DbSession,
    body: CreateTeacher,
    user: User = Depends(require_roles(UserRole.Owner))
):
  try:
    if body.password != body.confirm_password:
      raise HTTPException(
        status_code=400,
        detail="Password do not match!"
      )

    department = db.scalar(
      select(Department).where(
        Department.id == body.department_id, 
        Department.college_id == user.college_id
      )
    )
    if department is None:
      raise HTTPException(
        status_code=404,
        detail="Department not found!"
      )

    hashedPassword = password_hash.hash(body.password)
    
    newUser = User(
      name=body.name,
      email=body.email,
      password_hash=hashedPassword,
      college_id=user.college_id,
      role=UserRole.Teacher
    )

    db.add(newUser)
    db.flush()

    teacher = Teacher(
      employee_id=body.employee_id,
      designation=body.designation,
      user_id=newUser.id,
      department_id=body.department_id,
      college_id=user.college_id, # logged in user
    )

    db.add(teacher)
    db.commit()
    
    return { 
      "success": True, 
      "message": "Teacher created successfully!",
      "data": teacher
    }
  except Exception as exc:
    db.rollback()
    handle_exception(exc)
