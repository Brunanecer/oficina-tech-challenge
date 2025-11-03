from pydantic import BaseModel, Field
from typing import Optional

class VehicleBase(BaseModel):
    plate: str = Field(..., example="ABC1234")
    brand: str = Field(..., example="Fiat")
    model: str = Field(..., example="Uno")
    year: int = Field(..., example=2015)
    customer_id: int = Field(..., example=1)

class VehicleCreate(VehicleBase):
    pass

class VehicleUpdate(BaseModel):
    plate: Optional[str] = None
    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    customer_id: Optional[int] = None

class VehicleOut(VehicleBase):
    id: int

    class Config:
        from_attributes = True  # substitui orm_mode no Pydantic v2
