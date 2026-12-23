import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid, String, DateTime, ForeignKeyConstraint, UniqueConstraint, Boolean, Enum, ForeignKey
import sqlalchemy as sa

from app.models.base import Base
from app.models.enums import UserRole

if TYPE_CHECKING:
  from app.models.college import College
  from app.models.user import User
  from app.models.course import Course

class Student(Base):
  __tablename__ = "students"

  __table_args__ = (
    UniqueConstraint("roll_number", "college_id", name="uq_students_college_rollnumber"),
  )

  id: Mapped[uuid.UUID] = mapped_column(
    Uuid(as_uuid=True), 
    primary_key=True,
    default=uuid.uuid4
  )

  semester: Mapped[str] = mapped_column(String, nullable=False)
  roll_number: Mapped[str] = mapped_column(String, nullable=False)
  enrollment_date: Mapped[datetime] = mapped_column(
    DateTime(timezone=True), 
    nullable=False, 
    default=lambda: datetime.now(timezone.utc)
  )

  user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
  course_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("courses.id"), index=True, nullable=False)
  college_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("colleges.id"), nullable=False)

  user: Mapped["User"] =  relationship("User", back_populates="student_profile")
  course: Mapped["Course"] = relationship("Course", back_populates="students")
  college: Mapped["College"] = relationship("College", back_populates="students")
