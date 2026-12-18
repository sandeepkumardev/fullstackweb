from fastapi import Depends, HTTPException
from pwdlib import PasswordHash
from sqlalchemy import select

from app.schemas.college import CreateCourse
from app.dependencies.get_db import DbSession
from app.dependencies.user import get_current_user, require_roles
from app.models import User, Department, Course
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole

password_hash = PasswordHash.recommended()

def create_course(
    db: DbSession,
    body: CreateCourse,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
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

    course = Course(
      name=body.name,
      duration=body.duration,
      department_id=department.id,
      college_id=user.college_id
    )

    db.add(course)
    db.commit()
    
    return { "success": True, "message": "Course created successfully!", "data": course}
  except Exception as exc:
    db.rollback()
    handle_exception(exc)
