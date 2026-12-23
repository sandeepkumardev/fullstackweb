from fastapi import Depends, HTTPException
from pwdlib import PasswordHash
from sqlalchemy import select, func
from sqlalchemy.orm import joinedload

from app.schemas.college import CreateCourse
from app.dependencies.get_db import DbSession
from app.dependencies.user import get_current_user, require_roles
from app.models import User, Department, Course, Student
from app.utils.exceptions import handle_exception
from app.models.enums import UserRole

password_hash = PasswordHash.recommended()

def list_courses(
    db:DbSession,
    user: User = Depends(require_roles(UserRole.Owner))
  ):
  try:
    total_students = select(func.count(Student.id)).where(Student.course_id == Course.id).scalar_subquery()

    courses_res = db.execute(select(
      Course,
      total_students.label("total_students")
    ).options(
      joinedload(Course.department).load_only(Department.name)
    ).where(
      Course.college_id == user.college_id
    )).all()

    courses = []
    for course, total_students in courses_res:
      courses.append({
        "id": course.id,
        "name": course.name,
        "duration": course.duration,
        "department": { "name": course.department.name },
        "total_students": total_students
      })

    return { 
      "success": True, 
      "message": "Courses fetched successfully!",
      "data": courses
    }
  except Exception as exc:
    # db.rollback()
    handle_exception(exc)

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


# q = select(Department.id, Course.id)

# r1 = db.scalar(q)
# r2 = db.scalars(q).all()
# r3 = db.execute(q).all()

# print(r1)
# print(r2)
# print(r3)


(1,2)

a, b = (1,2)