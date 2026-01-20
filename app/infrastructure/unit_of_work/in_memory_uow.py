from app.application.ports.unit_of_work import UnitOfWork
from app.infrastructure.repositories.in_memory.work_order_repository import (
    InMemoryWorkOrderRepository,
)


class InMemoryUnitOfWork(UnitOfWork):
    def __init__(self):
        self.work_orders = InMemoryWorkOrderRepository()

    def commit(self) -> None:
        pass

    def rollback(self) -> None:
        pass
