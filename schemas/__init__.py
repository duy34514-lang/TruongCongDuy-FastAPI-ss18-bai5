from typing import List
from .student import StudentBase, StudentCreate, StudentResponse
from .workshop import WorkshopBase, WorkshopCreate, WorkshopResponse
from .registration import RegistrationCreate, RegistrationResponse


class StudentWithWorkshops(StudentResponse):
    workshops: List[WorkshopResponse] = []


class WorkshopWithStudents(WorkshopResponse):
    students: List[StudentResponse] = []


__all__ = [
    "StudentBase",
    "StudentCreate",
    "StudentResponse",
    "StudentWithWorkshops",
    "WorkshopBase",
    "WorkshopCreate",
    "WorkshopResponse",
    "WorkshopWithStudents",
    "RegistrationCreate",
    "RegistrationResponse",
]
