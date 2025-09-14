from dataclasses import dataclass
from typing import Optional

@dataclass
class Cliente:
    id_cliente: Optional[int] = None   # <- agora é opcional e tem default None
    nome: str = ""
    senha: str = ""
    tipo_plano: int = 0
    periodo_assinatura: int = 0
    ativo: bool = False
