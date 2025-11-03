import re
from dataclasses import dataclass

# aceita formato antigo (AAA-1234) e Mercosul (AAA1A23)
PLATE_RE = re.compile(r'^[A-Z]{3}\d{4}$|^[A-Z]{3}\d[A-Z]\d{2}$', re.IGNORECASE)

@dataclass(frozen=True)
class LicensePlate:
    value: str

    def __post_init__(self):
        v = (self.value or '').replace('-', '').upper().strip()
        if not PLATE_RE.match(v):
            raise ValueError("Placa inválida")
        object.__setattr__(self, "value", v)
