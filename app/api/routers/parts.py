from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.infrastructure.security.jwt import get_current_user
from app.infrastructure.db.session import get_db
from app.infrastructure.db.models import Part
from app.schemas.part import PartCreate, PartOut, PartUpdate

router = APIRouter(prefix="/parts", tags=["Peças"])

@router.get("/", response_model=List[PartOut])
def list_parts(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return db.query(Part).all()

@router.post("/", response_model=PartOut, status_code=status.HTTP_201_CREATED)
def create_part(payload: PartCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    if db.query(Part).filter_by(name=payload.name).first():
        raise HTTPException(400, "Peça já existe")
    obj = Part(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/{part_id}", response_model=PartOut)
def update_part(part_id: int, payload: PartUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(Part, part_id)
    if not obj: raise HTTPException(404, "Peça não encontrada")
    for k, v in payload.model_dump(exclude_unset=True).items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{part_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_part(part_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(Part, part_id)
    if not obj: raise HTTPException(404, "Peça não encontrada")
    db.delete(obj); db.commit()
    return None
