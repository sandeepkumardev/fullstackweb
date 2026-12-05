import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Uuid, String, DateTime, ForeignKeyConstraint, UniqueConstraint, Boolean, Enum
import sqlalchemy as sa

from app.models.base import Base
from app.models.enums import UserRole

if TYPE_CHECKING:
  from app.models.college import College

class Student(Base):
  __tablename__ = "students"


  id: Mapped[uuid.UUID] = mapped_column(
    Uuid(as_uuid=True), 
    primary_key=True,
    default=uuid.uuid4
  )

  rollNo:

  deparment: "cs"

  year:


