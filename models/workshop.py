import enum
from sqlalchemy import Column, String, Integer, Enum, DateTime
from sqlalchemy.orm import relationship
from database import Base


class WorkshopStatus(str, enum.Enum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"
    CANCELLED = "CANCELLED"


class Workshop(Base):
    __tablename__ = "workshops"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(500), nullable=True)
    maximum_participants = Column(Integer, nullable=False)
    status = Column(Enum(WorkshopStatus), default=WorkshopStatus.OPEN)
    start_time = Column(DateTime, nullable=False)

    registrations = relationship("Registration", back_populates="workshop")
