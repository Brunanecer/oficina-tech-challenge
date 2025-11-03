from dataclasses import dataclass, field
from datetime import datetime
from typing import List
from ..value_objects.work_order_status import WorkOrderStatus

@dataclass
class ServiceLine:
    service_id: int
    name: str
    price: float
    time_estimated_min: int

@dataclass
class PartLine:
    part_id: int
    name: str
    unit_price: float
    quantity: int

@dataclass
class WorkOrder:
    id: int | None
    customer_id: int
    vehicle_id: int
    status: WorkOrderStatus = WorkOrderStatus.RECEBIDA
    services: List[ServiceLine] = field(default_factory=list)
    parts: List[PartLine] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    approved: bool = False

    def total(self) -> float:
        """Calcula o valor total da OS (serviços + peças)."""
        s = sum(x.price for x in self.services)
        p = sum(x.unit_price * x.quantity for x in self.parts)
        return round(s + p, 2)

    def set_status(self, new_status: WorkOrderStatus):
        """Atualiza o status da OS garantindo transições válidas."""
        transitions = {
            WorkOrderStatus.RECEBIDA: {WorkOrderStatus.EM_DIAGNOSTICO},
            WorkOrderStatus.EM_DIAGNOSTICO: {WorkOrderStatus.AGUARDANDO_APROVACAO},
            WorkOrderStatus.AGUARDANDO_APROVACAO: {WorkOrderStatus.EM_EXECUCAO},
            WorkOrderStatus.EM_EXECUCAO: {WorkOrderStatus.FINALIZADA},
            WorkOrderStatus.FINALIZADA: {WorkOrderStatus.ENTREGUE},
            WorkOrderStatus.ENTREGUE: set(),
        }
        if new_status not in transitions[self.status]:
            raise ValueError("Transição de status inválida")
        self.status = new_status
        self.updated_at = datetime.utcnow()
