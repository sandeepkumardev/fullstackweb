from typing import Annotated
from fastapi import Form, Depends, HTTPException
from pwdlib import PasswordHash

from app.schemas.college import CreateDepartment, CreateTeacher
from app.dependencies.get_db import DbSession
from app.dependencies.user import get_current_user
from app.models.user import User
from app.models.teacher import Teacher
from app.models.department import Department
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole

password_hash = PasswordHash.recommended()

def create_department(
    db: DbSession,
    body: CreateDepartment,
    user: User = Depends(get_current_user)
  ):
  try:
    department = Department(
      name=body.name,
      college_id=user.college_id
    )

    db.add(department)
    db.commit()
    
    return { "success": True, "data": department}
  except Exception as exc:
    db.rollback()
    handle_exception(exc)

def create_course():
  pass

def create_teacher(
    db:DbSession,
    body: CreateTeacher,
    user: User = Depends(get_current_user)
):
  try:
    if body.password != body.confirmPassword:
      raise HTTPException(
        status_code=400,
        detail="Password do not match!"
      )

    passwordHash = password_hash.hash(body.password)
    
    newUser = User(
      name=body.name,
      email=body.email,
      password_hash=passwordHash,
      college_id=user.college_id,
      role=UserRole.Teacher
    )

    db.add(newUser)
    db.flush()

    teacher = Teacher(
      employee_id="54236",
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
    }
  except Exception as exc:
    db.rollback()
    handle_exception(exc)

def create_student():
  pass
