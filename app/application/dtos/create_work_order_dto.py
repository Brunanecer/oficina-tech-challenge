from dataclasses import dataclass
from typing import List


@dataclass
class ServiceInputDTO:
    service_id: int
    name: str
    price: float
    time_estimated_min: int


@dataclass
class PartInputDTO:
    part_id: int
    name: str
    unit_price: float
    quantity: int


@dataclass
class CreateWorkOrderDTO:
    customer_id: int
    vehicle_id: int
    services: List[ServiceInputDTO]
    parts: List[PartInputDTO]
