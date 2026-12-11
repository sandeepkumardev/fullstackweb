from app.models.base import Base
from app.models.college import College
from app.models.user import User
from app.models.file import File
from app.models.student import Student
from app.models.teacher import Teacher
from app.models.course import Course
from app.models.department import Department

__all__ = [
  "Base",
  "College",
  "User",
  "File",
  "Student",
  "Teacher",
  "Course",
  "Department"
]