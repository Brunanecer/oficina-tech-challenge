from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.infrastructure.security.jwt import get_current_user
from app.infrastructure.db.session import get_db
from app.infrastructure.db.models import ServiceItem
from app.schemas.service import ServiceCreate, ServiceOut, ServiceUpdate

router = APIRouter(prefix="/services", tags=["Serviços"])

@router.get("/", response_model=List[ServiceOut])
def list_services(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return db.query(ServiceItem).all()

@router.post("/", response_model=ServiceOut, status_code=status.HTTP_201_CREATED)
def create_service(payload: ServiceCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    if db.query(ServiceItem).filter_by(name=payload.name).first():
        raise HTTPException(400, "Serviço já existe")
    obj = ServiceItem(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/{service_id}", response_model=ServiceOut)
def update_service(service_id: int, payload: ServiceUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(ServiceItem, service_id)
    if not obj: raise HTTPException(404, "Serviço não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{service_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_service(service_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(ServiceItem, service_id)
    if not obj: raise HTTPException(404, "Serviço não encontrado")
    db.delete(obj); db.commit()
    return None
