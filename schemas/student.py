from pydantic import BaseModel, EmailStr, ConfigDict
from models import StudentStatus


class StudentBase(BaseModel):
    student_code: str
    full_name: str
    email: EmailStr
    status: StudentStatus = StudentStatus.ACTIVE


class StudentCreate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

