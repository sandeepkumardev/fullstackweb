from pydantic import BaseModel, Field, field_validator, EmailStr

class CreateDepartment(BaseModel):
  name: str = Field(min_length=3, max_length=150)

  @field_validator(
    "name",
    mode="before"
  )
  @classmethod
  def remove_whitespace(cls, value):
    value = value.strip()
    if not value:
      raise ValueError("This field is required!")
    return value

class CreateTeacher(BaseModel):
  name: str = Field(min_length=3, max_length=100)
  email: EmailStr
  password: str = Field(min_length=8, max_length=50)
  confirmPassword: str = Field(min_length=8, max_length=50)
  designation: str = Field(min_length=3, max_length=100)
  department_id: str

  @field_validator(
    "name",
    "email",
    "password",
    "confirmPassword",
    "designation",
    "department_id",
    mode="before"
  )
  @classmethod
  def remove_whitespace(cls, value):
    value = value.strip()
    if not value:
      raise ValueError("This field is required!")
    return value