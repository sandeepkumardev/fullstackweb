from fastapi import Depends
from pwdlib import PasswordHash
from sqlalchemy import select

from app.schemas.college import CreateDepartment
from app.dependencies.get_db import DbSession
from app.dependencies.user import require_roles
from app.models import User, Department
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole

password_hash = PasswordHash.recommended()

def list_departments(
    db:DbSession,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
    departments = db.scalars(select(Department).where(
      Department.college_id == user.college_id
    )).all()

    return { 
      "success": True, 
      "message": "Departments fetched successfully!",
      "data": departments
    }
  except Exception as exc:
    db.rollback()
    handle_exception(exc)

def create_department(
    db: DbSession,
    body: CreateDepartment,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
    department = Department(
      name=body.name,
      college_id=user.college_id
    )

    db.add(department)
    db.commit()
    
    return { "success": True, "message": "Department created successfully!", "data": department}
  except Exception as exc:
    db.rollback()
    handle_exception(exc)
