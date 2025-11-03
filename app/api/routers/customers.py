from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.infrastructure.security.jwt import get_current_user
from app.infrastructure.db.session import get_db
from app.infrastructure.db.models import Customer
from app.schemas.customer import CustomerCreate, CustomerOut, CustomerUpdate

router = APIRouter(prefix="/customers", tags=["Clientes"])

@router.get("/", response_model=List[CustomerOut])
def list_customers(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    return db.query(Customer).all()

@router.post("/", response_model=CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    if db.query(Customer).filter_by(cpf_cnpj=payload.cpf_cnpj).first():
        raise HTTPException(400, "CPF/CNPJ já cadastrado")
    obj = Customer(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/{customer_id}", response_model=CustomerOut)
def get_customer(customer_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(Customer, customer_id)
    if not obj: raise HTTPException(404, "Cliente não encontrado")
    return obj

@router.put("/{customer_id}", response_model=CustomerOut)
def update_customer(customer_id: int, payload: CustomerUpdate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(Customer, customer_id)
    if not obj: raise HTTPException(404, "Cliente não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items(): setattr(obj, k, v)
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(customer_id: int, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    obj = db.get(Customer, customer_id)
    if not obj: raise HTTPException(404, "Cliente não encontrado")
    db.delete(obj); db.commit()
    return None
