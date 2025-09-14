from typing import Optional, List
from data.model.admin_model import Administrador
from data.sql.admin_sql import *
from data.util import get_connection  # sua função que devolve conn

def inserir_administrador(admin: Administrador) -> Optional[int]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(INSERIR, (admin.master,))
        conn.commit()
        return cursor.lastrowid

def alterar_administrador(admin: Administrador) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            ALTERAR,
            (admin.master, admin.id_administrador) 
        )
        conn.commit()
        return cursor.rowcount > 0

def excluir_administrador(id_administrador: int) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(EXCLUIR, (id_administrador,))
        conn.commit()
        return cursor.rowcount > 0

def obter_administrador_por_id(id_administrador: int) -> Optional[Administrador]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(OBTER_POR_ID, (id_administrador,))
        row = cursor.fetchone()
        if row is None:
            return None
        return Administrador(
            id_administrador=row["id_administrador"],
            master=bool(row["master"])
        )

def obter_todos_administradores() -> List[Administrador]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(OBTER_TODOS)
        rows = cursor.fetchall()
        return [
            Administrador(
                id_administrador=row["id_administrador"],
                master=bool(row["master"])
            )
            for row in rows
        ]
