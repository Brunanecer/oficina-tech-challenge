from pydantic import BaseModel, Field
from typing import Optional

class PartBase(BaseModel):
    name: str = Field(..., example="Filtro de óleo")
    unit_price: float = Field(..., example=35.50)
    stock_qty: int = Field(..., example=100)

class PartCreate(PartBase):
    pass

class PartUpdate(BaseModel):
    name: Optional[str] = None
    unit_price: Optional[float] = None
    stock_qty: Optional[int] = None

class PartOut(PartBase):
    id: int

    class Config:
        from_attributes = True
