from database import Base
from .student import Student, StudentStatus
from .workshop import Workshop, WorkshopStatus
from .registration import Registration, RegistrationStatus

__all__ = [
    "Base",
    "Student",
    "StudentStatus",
    "Workshop",
    "WorkshopStatus",
    "Registration",
    "RegistrationStatus",
]
