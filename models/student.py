import enum
from sqlalchemy import Column, String, Integer, Enum
from sqlalchemy.orm import relationship
from database import Base


class StudentStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, index=True, primary_key=True)
    student_code = Column(String(50), unique=True, index=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    status = Column(Enum(StudentStatus), default=StudentStatus.ACTIVE)

    registrations = relationship("Registration", back_populates="student")
