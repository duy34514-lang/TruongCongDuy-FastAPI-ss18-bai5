from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import schemas
from database import get_db
from services import student_service

router = APIRouter(prefix="/students", tags=["Students"])


@router.post(
    "/", response_model=schemas.StudentResponse, status_code=status.HTTP_201_CREATED
)
async def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    success, result = student_service.create_student_service(db=db, student=student)

    if not success:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)
    return result


@router.get("/", response_model=list[schemas.StudentResponse])
async def get_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    success, result = student_service.get_students_services(db, skip, limit)
    return result


@router.get("/{id}/workshops")
async def get_student_workshop(id: int, db: Session = Depends(get_db)):
    success, result = student_service.get_student_workshops_service(db, id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result)
    return result
