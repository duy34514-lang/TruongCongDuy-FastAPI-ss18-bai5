from sqlalchemy.orm import Session
import models
import schemas


def create_student_service(db: Session, student: schemas.StudentCreate):
    db_student = (
        db.query(models.Student)
        .filter(
            (models.Student.email == student.email)
            | (models.Student.student_code == student.student_code)
        )
        .first()
    )

    if db_student:
        return False, "Mã sinh viên hoặc Email đã tồn tại trong hệ thống"

    new_student = models.Student(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return True, new_student


def get_students_services(db: Session, skip: int = 0, limit: int = 100):
    students = db.query(models.Student).offset(skip).limit(limit).all()
    return True, students


def get_student_workshops_service(db: Session, student_id: int):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        return False, "Sinh viên không tồn tại"

    registered_workshops = [
        reg.workshop
        for reg in student.registrations
        if reg.status == models.RegistrationStatus.REGISTERED
    ]

    data = {
        "id": student.id,
        "student_code": student.student_code,
        "full_name": student.full_name,
        "email": student.email,
        "status": student.status,
        "workshops": registered_workshops,
    }
    return True, data
