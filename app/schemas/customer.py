from pydantic import BaseModel, Field
from typing import Optional

class CustomerBase(BaseModel):
    name: str = Field(..., example="João da Silva")
    cpf_cnpj: str = Field(..., example="12345678900")

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    cpf_cnpj: Optional[str] = None

class CustomerOut(CustomerBase):
    id: int

    class Config:
        orm_mode = True
