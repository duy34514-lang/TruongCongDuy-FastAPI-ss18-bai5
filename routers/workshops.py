from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import schemas
from database import get_db
from services import workshop_service

router = APIRouter(prefix="/workshops", tags=["Workshops"])


@router.post(
    "/", response_model=schemas.WorkshopResponse, status_code=status.HTTP_201_CREATED
)
async def create_workshop(
    workshop: schemas.WorkshopCreate, db: Session = Depends(get_db)
):
    success, result = workshop_service.create_workshop_service(db=db, workshop=workshop)
    if not success:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)
    return result


@router.get("/", response_model=list[schemas.WorkshopResponse])
async def get_workshops(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    success, result = workshop_service.get_workshops_service(
        skip=skip, limit=limit, db=db
    )
    return result


@router.get("/{id}", response_model=schemas.WorkshopResponse)
def get_workshop_detail(id: int, db: Session = Depends(get_db)):
    success, result = workshop_service.get_workshop_detail_service(db, id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result)
    return result


@router.get("/{id}/students", response_model=schemas.WorkshopWithStudents)
def get_workshop_students(id: int, db: Session = Depends(get_db)):
    success, result = workshop_service.get_workshop_students_service(db, id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result)
    return result
