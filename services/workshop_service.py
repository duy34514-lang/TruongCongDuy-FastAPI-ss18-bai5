from sqlalchemy.orm import Session
import models
import schemas


def create_workshop_service(db: Session, workshop: schemas.WorkshopCreate):
    new_workshop = models.Workshop(**workshop.model_dump())
    db.add(new_workshop)
    db.commit()
    db.refresh(new_workshop)
    return True, new_workshop


def get_workshops_service(db: Session, skip: int, limit: int):
    workshops = db.query(models.Workshop).offset(skip).limit(limit).all()
    return True, workshops


def get_workshop_detail_service(db: Session, workshop_id: int):
    workshop = (
        db.query(models.Workshop).filter(models.Workshop.id == workshop_id).first()
    )
    if not workshop:
        return False, "Không tìm thấy workshop."
    return True, workshop


def get_workshop_students_service(db: Session, workshop_id: int):
    workshop = (
        db.query(models.Workshop).filter(models.Workshop.id == workshop_id).first()
    )
    if not workshop:
        return False, "Không tìm thấy workshop."

    active_students = [
        reg.student
        for reg in workshop.registrations
        if reg.status == models.RegistrationStatus.REGISTERED
    ]

    data = {
        "id": workshop.id,
        "title": workshop.title,
        "description": workshop.description,
        "maximum_participants": workshop.maximum_participants,
        "status": workshop.status,
        "start_time": workshop.start_time,
        "students": active_students,
    }
    return True, data
