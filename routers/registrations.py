from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import schemas
from database import get_db
from services import registration_service

router = APIRouter(prefix="/registrations", tags=["Registrations"])


@router.post(
    "/",
    response_model=schemas.RegistrationResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_workshop(reg: schemas.RegistrationCreate, db: Session = Depends(get_db)):
    success, result = registration_service.register_workshop_service(db, reg)
    if not success:
        if "không tồn tại" in result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)
    return result


@router.put("/{id}/cancel", response_model=schemas.RegistrationResponse)
def cancel_registration(id: int, db: Session = Depends(get_db)):
    success, result = registration_service.cancel_registration_service(db, id)
    if not success:
        if "Không tìm thấy" in result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)
    return result
