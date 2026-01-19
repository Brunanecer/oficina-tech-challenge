from typing import Protocol, List
from app.domain.entities.work_order import WorkOrder


class WorkOrderRepository(Protocol):
    def add(self, work_order: WorkOrder) -> None:
        ...

    def get_by_id(self, work_order_id: int) -> WorkOrder | None:
        ...

    def list_all(self) -> List[WorkOrder]:
        ...
