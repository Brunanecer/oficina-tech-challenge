from pydantic import BaseModel, Field
from typing import Optional

class ServiceBase(BaseModel):
    name: str = Field(..., example="Troca de óleo")
    price: float = Field(..., example=150.0)
    time_estimated_min: int = Field(..., example=60)

class ServiceCreate(ServiceBase):
    pass

class ServiceUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    time_estimated_min: Optional[int] = None

class ServiceOut(ServiceBase):
    id: int

    class Config:
        from_attributes = True  # compatível com Pydantic v2
