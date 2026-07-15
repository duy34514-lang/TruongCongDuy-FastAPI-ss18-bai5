from pydantic import BaseModel, ConfigDict
from datetime import datetime
from models import RegistrationStatus


class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int


class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: datetime
    status: RegistrationStatus

    model_config = ConfigDict(from_attributes=True)
