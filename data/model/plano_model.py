from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Plano:
    nome: str
    preco: int
    tipo_plano: str
    duracao: int
    id_plano: Optional[int] = field(default=None)