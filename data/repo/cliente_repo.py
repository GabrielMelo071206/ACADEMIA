from typing import Optional, List
from data.model.cliente_model import Cliente
from data.sql.cliente_sql import *
from data.util import get_connection
import os
from datetime import date

def inserir_cliente(cliente: Cliente) -> Optional[int]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(INSERIR_CLIENTE, (
            cliente.nome,
            cliente.senha,
            cliente.tipo_plano,
            cliente.periodo_assinatura,
            cliente.ativo
        ))
        conn.commit()
        return cursor.lastrowid

def alterar_cliente(cliente: Cliente) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(ALTERAR_CLIENTE, (
            cliente.nome,
            cliente.senha,
            cliente.tipo_plano,
            cliente.periodo_assinatura,
            cliente.ativo,
            cliente.id_cliente
        ))
        conn.commit()
        return cursor.rowcount > 0

def excluir_cliente(id_cliente: int) -> bool:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(EXCLUIR_CLIENTE, (id_cliente,))
        conn.commit()
        return cursor.rowcount > 0

def obter_cliente_por_id(id_cliente: int) -> Optional[Cliente]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(OBTER_CLIENTE_POR_ID, (id_cliente,))
        row = cursor.fetchone()
        if row is None:
            return None
        return Cliente(
            id_cliente=row["id_cliente"],
            nome=row["nome"],
            senha=row["senha"],
            tipo_plano=row["tipo_plano"],
            periodo_assinatura=row["periodo_assinatura"],
            ativo=bool(row["ativo"])
        )

def obter_todos_clientes() -> List[Cliente]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(OBTER_TODOS_CLIENTE)
        rows = cursor.fetchall()
        return [
            Cliente(
                id_cliente=row["id_cliente"],
                nome=row["nome"],
                senha=row["senha"],
                tipo_plano=row["tipo_plano"],
                periodo_assinatura=row["periodo_assinatura"],
                ativo=bool(row["ativo"])
            )
            for row in rows
        ]

def obter_cliente_por_nome(nome: str) -> List[Cliente]:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(OBTER_CLIENTE_POR_NOME, (nome,))
        rows = cursor.fetchall()
        return [
            Cliente(
                id_cliente=row["id_cliente"],
                nome=row["nome"],
                senha=row["senha"],
                tipo_plano=row["tipo_plano"],
                periodo_assinatura=row["periodo_assinatura"],
                ativo=bool(row["ativo"])
            )
            for row in rows
        ]

def atualizar_duracao_clientes_diaria():
    """
    Atualiza a duração dos clientes, executando apenas uma vez por dia
    """
    arquivo_controle = "data/ultima_cobranca.txt"
    hoje = str(date.today())
    
    # Cria o diretório se não existir
    os.makedirs(os.path.dirname(arquivo_controle), exist_ok=True)
    
    # Verifica se já executou hoje
    if os.path.exists(arquivo_controle):
        with open(arquivo_controle, 'r') as f:
            ultima_execucao = f.read().strip()
            if ultima_execucao == hoje:
                print(f"Cobrança já executada hoje ({hoje}), pulando...")
                return
    
    print(f"Executando cobrança diária em {hoje}")
    
    # Executa a lógica de cobrança
    clientes = obter_todos_clientes()
    clientes_processados = 0
    
    for cliente in clientes:
        if cliente.ativo and cliente.periodo_assinatura > 0:
            cliente.periodo_assinatura -= 1
            
            if cliente.periodo_assinatura <= 0:
                cliente.periodo_assinatura = 0
                cliente.ativo = False
                print(f"Cliente {cliente.nome} (ID: {cliente.id_cliente}) - Assinatura expirada")
            else:
                print(f"Cliente {cliente.nome} (ID: {cliente.id_cliente}) - {cliente.periodo_assinatura} dias restantes")
            
            alterar_cliente(cliente)
            clientes_processados += 1
    
    # Salva a data de execução
    with open(arquivo_controle, 'w') as f:
        f.write(hoje)
    
    print(f"Cobrança diária finalizada - {clientes_processados} clientes processados")