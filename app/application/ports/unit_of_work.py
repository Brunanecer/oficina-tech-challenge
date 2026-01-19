from typing import Protocol
from app.application.ports.repositories.work_order_repository import (
    WorkOrderRepository,
)


class UnitOfWork(Protocol):
    work_orders: WorkOrderRepository

    def commit(self) -> None:
        ...

    def rollback(self) -> None:
        ...
