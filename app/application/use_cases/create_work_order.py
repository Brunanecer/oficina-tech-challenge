from app.application.dtos.create_work_order_dto import CreateWorkOrderDTO
from app.application.ports.unit_of_work import UnitOfWork
from app.domain.entities.work_order import WorkOrder, ServiceLine, PartLine


class CreateWorkOrderUseCase:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    def execute(self, dto: CreateWorkOrderDTO) -> WorkOrder:
        work_order = WorkOrder(
            id=None,
            customer_id=dto.customer_id,
            vehicle_id=dto.vehicle_id,
            services=[
                ServiceLine(
                    service_id=s.service_id,
                    name=s.name,
                    price=s.price,
                    time_estimated_min=s.time_estimated_min,
                )
                for s in dto.services
            ],
            parts=[
                PartLine(
                    part_id=p.part_id,
                    name=p.name,
                    unit_price=p.unit_price,
                    quantity=p.quantity,
                )
                for p in dto.parts
            ],
        )

        self.uow.work_orders.add(work_order)
        self.uow.commit()

        return work_order
