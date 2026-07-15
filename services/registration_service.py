from sqlalchemy.orm import Session
import models
import schemas


def register_workshop_service(db: Session, reg: schemas.RegistrationCreate):
    student = (
        db.query(models.Student).filter(models.Student.id == reg.student_id).first()
    )
    if not student:
        return False, "Sinh viên không tồn tại."
    if student.status != models.StudentStatus.ACTIVE:
        return False, "Sinh viên ngưng hoạt động. Không được đăng ký."

    workshop = (
        db.query(models.Workshop).filter(models.Workshop.id == reg.workshop_id).first()
    )
    if not workshop:
        return False, "Workshop không tồn tại."
    if workshop.status != models.WorkshopStatus.OPEN:
        return False, "Workshop hiện không mở nhận đăng ký."

    existing_reg = (
        db.query(models.Registration)
        .filter(
            models.Registration.student_id == reg.student_id,
            models.Registration.workshop_id == reg.workshop_id,
            models.Registration.status == models.RegistrationStatus.REGISTERED,
        )
        .first()
    )
    if existing_reg:
        return False, "Sinh viên này đã đăng ký workshop này rồi."

    current_participants = (
        db.query(models.Registration)
        .filter(
            models.Registration.workshop_id == reg.workshop_id,
            models.Registration.status == models.RegistrationStatus.REGISTERED,
        )
        .count()
    )
    if current_participants >= workshop.maximum_participants:
        return False, "Workshop đã đạt giới hạn người tham gia."

    new_reg = models.Registration(
        student_id=reg.student_id, workshop_id=reg.workshop_id
    )
    db.add(new_reg)
    db.commit()
    db.refresh(new_reg)
    return True, new_reg


def cancel_registration_service(db: Session, reg_id: int):
    registration = (
        db.query(models.Registration).filter(models.Registration.id == reg_id).first()
    )
    if not registration:
        return False, "Không tìm thấy bản ghi đăng ký."
    if registration.status == models.RegistrationStatus.CANCELLED:
        return False, "Đăng ký này đã được hủy trước đó."

    registration.status = models.RegistrationStatus.CANCELLED
    db.commit()
    db.refresh(registration)
    return True, registration
