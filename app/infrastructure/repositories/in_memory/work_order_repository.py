from typing import List
from app.domain.entities.work_order import WorkOrder
from app.application.ports.repositories.work_order_repository import (
    WorkOrderRepository,
)


class InMemoryWorkOrderRepository(WorkOrderRepository):
    def __init__(self):
        self._items: List[WorkOrder] = []
        self._auto_increment = 1

    def add(self, work_order: WorkOrder) -> None:
        work_order.id = self._auto_increment
        self._auto_increment += 1
        self._items.append(work_order)

    def get_by_id(self, work_order_id: int) -> WorkOrder | None:
        for wo in self._items:
            if wo.id == work_order_id:
                return wo
        return None

    def list_all(self) -> List[WorkOrder]:
        return list(self._items)
