import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid, String, DateTime, ForeignKeyConstraint, UniqueConstraint, Boolean, Enum, ForeignKey
import sqlalchemy as sa

from app.models.base import Base
from app.models.enums import UserRole

if TYPE_CHECKING:
  from app.models import Department, Student, College

class Course(Base):
  __tablename__ = "courses"

  __table_args__ = (
    UniqueConstraint("name", "college_id", name="uq_courses_college_name"),
  )

  id: Mapped[uuid.UUID] = mapped_column(
    Uuid(as_uuid=True), 
    primary_key=True,
    default=uuid.uuid4
  )

  name: Mapped[str] = mapped_column(String(200), nullable=False)
  duration: Mapped[str] = mapped_column(String(50), nullable=False)

  department_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("departments.id"), index=True, nullable=False)
  college_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("colleges.id"), index=True, nullable=False)

  department: Mapped["Department"] = relationship("Department", back_populates="courses")
  college: Mapped["College"] = relationship("College", back_populates="courses")
  students: Mapped[list["Student"]] = relationship("Student", back_populates="course")