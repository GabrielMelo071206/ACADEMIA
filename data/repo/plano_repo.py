from typing import Optional, List
from data.model.plano_model import *
from data.sql.plano_sql import *
from data.util import get_connection

def inserir_plano(plano: Plano) -> Optional[int]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(INSERIR_PLANO, (plano.nome, plano.tipo_plano, plano.duracao, plano.preco))
        conn.commit()
        return cursor.lastrowid

def alterar_plano(plano: Plano) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(ALTERAR_PLANO, (plano.nome, plano.tipo_plano, plano.duracao, plano.preco, plano.id_plano))
        conn.commit()
        return cursor.rowcount > 0

def excluir_plano(id_plano: int) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(EXCLUIR_PLANO, (id_plano,))
        conn.commit()
        return cursor.rowcount > 0

def obter_plano_por_id(id_plano: int) -> Optional[Plano]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(OBTER_PLANO_POR_ID, (id_plano,))
        row = cursor.fetchone()
        if row is None:
            return None
        return Plano(
            id_plano=row["id_plano"],
            nome=row["nome"],
            tipo_plano=row["tipo_plano"],
            duracao=row["duracao"],
            preco=row["preco"]

        )

def obter_todos_planos() -> List[Plano]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(OBTER_TODOS_PLANOS)
        rows = cursor.fetchall()
        return [
            Plano(
                id_plano=row["id_plano"],
                nome=row["nome"],
                tipo_plano=row["tipo_plano"],
                duracao=row["duracao"],
                preco=row["preco"]
                )
                
            for row in rows
        ]
