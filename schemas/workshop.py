from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional
from models import WorkshopStatus


class WorkshopBase(BaseModel):
    title: str
    description: Optional[str] = None
    maximum_participants: int
    status: WorkshopStatus = WorkshopStatus.OPEN
    start_time: datetime


class WorkshopCreate(WorkshopBase):
    pass


class WorkshopResponse(WorkshopBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
