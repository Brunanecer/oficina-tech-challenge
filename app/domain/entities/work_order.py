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

    approved: bool | None = None
    deleted_at: datetime | None = None

    def total(self) -> float:
        s = sum(x.price for x in self.services)
        p = sum(x.unit_price * x.quantity for x in self.parts)
        return round(s + p, 2)

    def approve_budget(self, approved: bool):
        if self.status != WorkOrderStatus.AGUARDANDO_APROVACAO:
            raise ValueError(
                "Orçamento só pode ser aprovado quando a OS estiver aguardando aprovação"
            )

        self.approved = approved

        if approved:
            self.status = WorkOrderStatus.EM_EXECUCAO

        self.updated_at = datetime.utcnow()

    def delete(self):
        if self.deleted_at is not None:
            return
        self.deleted_at = datetime.utcnow()

    def is_visible_in_list(self) -> bool:
        if self.deleted_at is not None:
            return False

        if self.status in {
            WorkOrderStatus.FINALIZADA,
            WorkOrderStatus.ENTREGUE,
        }:
            return False

        return True

    def set_status(self, new_status: WorkOrderStatus):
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

        if (
            self.status == WorkOrderStatus.AGUARDANDO_APROVACAO
            and new_status == WorkOrderStatus.EM_EXECUCAO
            and self.approved is not True
        ):
            raise ValueError(
                "OS não pode entrar em execução sem orçamento aprovado"
            )

        self.status = new_status
        self.updated_at = datetime.utcnow()
