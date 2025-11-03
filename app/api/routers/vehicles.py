from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.infrastructure.security.jwt import get_current_user
from app.infrastructure.db.session import get_db
from app.infrastructure.db.models import Vehicle, Customer
from app.schemas.vehicle import VehicleCreate, VehicleOut, VehicleUpdate

router = APIRouter(prefix="/vehicles", tags=["Veículos"])

@router.get("/", response_model=List[VehicleOut])
def list_vehicles(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return db.query(Vehicle).all()

@router.post("/", response_model=VehicleOut, status_code=status.HTTP_201_CREATED)
def create_vehicle(payload: VehicleCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    if db.query(Vehicle).filter_by(plate=payload.plate).first():
        raise HTTPException(400, "Placa já cadastrada")
    if not db.get(Customer, payload.customer_id):
        raise HTTPException(404, "Cliente não encontrado")
    obj = Vehicle(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/{vehicle_id}", response_model=VehicleOut)
def update_vehicle(vehicle_id: int, payload: VehicleUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(Vehicle, vehicle_id)
    if not obj: raise HTTPException(404, "Veículo não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{vehicle_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(Vehicle, vehicle_id)
    if not obj: raise HTTPException(404, "Veículo não encontrado")
    db.delete(obj); db.commit()
    return None
