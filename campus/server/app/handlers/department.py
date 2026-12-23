from fastapi import Depends
from pwdlib import PasswordHash
from sqlalchemy import select, func

from app.schemas.college import CreateDepartment
from app.dependencies.get_db import DbSession
from app.dependencies.user import require_roles
from app.models import User, Department, Course
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole

password_hash = PasswordHash.recommended()

def list_departments(
    db:DbSession,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
    total_courses = select(func.count(Course.id)).where(Course.department_id == Department.id).scalar_subquery()

    departments_res = db.execute(select(
      Department, 
      total_courses.label("total_courses")
    ).where(
      Department.college_id == user.college_id
    )).all()

    # list comprehension
    departments = [
      {
        "id": department.id,
        "name": department.name,
        "total_courses": total_courses
      } for department, total_courses in departments_res
    ]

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
