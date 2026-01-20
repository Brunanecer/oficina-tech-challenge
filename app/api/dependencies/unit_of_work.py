# app/api/dependencies/unit_of_work.py

from app.infrastructure.unit_of_work.in_memory_uow import InMemoryUnitOfWork
from app.application.ports.unit_of_work import UnitOfWork


def get_uow() -> UnitOfWork:
    return InMemoryUnitOfWork()
