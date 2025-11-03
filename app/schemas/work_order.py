from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class WorkOrderStatus(str, Enum):
    RECEBIDA = "RECEBIDA"
    EM_DIAGNOSTICO = "EM_DIAGNOSTICO"
    AGUARDANDO_APROVACAO = "AGUARDANDO_APROVACAO"
    EM_EXECUCAO = "EM_EXECUCAO"
    FINALIZADA = "FINALIZADA"
    ENTREGUE = "ENTREGUE"

class WorkOrderBase(BaseModel):
    customer_id: int
    vehicle_id: int
    status: WorkOrderStatus = WorkOrderStatus.RECEBIDA
    approved: bool = False

class WorkOrderCreate(WorkOrderBase):
    pass

class WorkOrderUpdate(BaseModel):
    status: Optional[WorkOrderStatus] = None
    approved: Optional[bool] = None

class WorkOrderOut(WorkOrderBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
