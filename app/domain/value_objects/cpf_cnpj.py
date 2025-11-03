import re
from dataclasses import dataclass

CPF_RE = re.compile(r'^\d{11}$')
CNPJ_RE = re.compile(r'^\d{14}$')

def _validate_cpf(num: str) -> bool:
    # validação simplificada (p/ MVP)
    return bool(CPF_RE.match(num))

def _validate_cnpj(num: str) -> bool:
    # validação simplificada (p/ MVP)
    return bool(CNPJ_RE.match(num))

@dataclass(frozen=True)
class CpfCnpj:
    value: str

    def __post_init__(self):
        v = re.sub(r'\D', '', self.value or '')
        object.__setattr__(self, "value", v)
        if not (_validate_cpf(v) or _validate_cnpj(v)):
            raise ValueError("CPF/CNPJ inválido")
