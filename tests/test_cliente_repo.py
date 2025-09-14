import pytest
from data.model.cliente_model import Cliente
from data.repo.cliente_repo import (
    inserir_cliente,
    alterar_cliente,
    excluir_cliente,
    obter_cliente_por_id,
    obter_todos_clientes,
    obter_cliente_por_nome
)

@pytest.fixture
def cliente_teste():
    return Cliente(
        id_cliente=None,
        nome="Gabriel",
        senha="123456",
        tipo_plano="Premium",
        periodo_assinatura=30,
        ativo=True
    )

def test_inserir_cliente(cliente_teste):
    cliente_id = inserir_cliente(cliente_teste)
    assert cliente_id is not None
    cliente_teste.id_cliente = cliente_id  # Atualiza o id para próximos testes

def test_obter_cliente_por_id(cliente_teste):
    # Primeiro insere
    cliente_id = inserir_cliente(cliente_teste)
    cliente_teste.id_cliente = cliente_id
    cliente_db = obter_cliente_por_id(cliente_id)
    assert cliente_db is not None
    assert cliente_db.nome == cliente_teste.nome
    assert cliente_db.tipo_plano == cliente_teste.tipo_plano

def test_alterar_cliente(cliente_teste):
    cliente_id = inserir_cliente(cliente_teste)
    cliente_teste.id_cliente = cliente_id
    # Altera nome e plano
    cliente_teste.nome = "Gabriel Melo"
    cliente_teste.tipo_plano = "Standard"
    resultado = alterar_cliente(cliente_teste)
    assert resultado is True
    cliente_db = obter_cliente_por_id(cliente_id)
    assert cliente_db.nome == "Gabriel Melo"
    assert cliente_db.tipo_plano == "Standard"

def test_excluir_cliente(cliente_teste):
    cliente_id = inserir_cliente(cliente_teste)
    resultado = excluir_cliente(cliente_id)
    assert resultado is True
    cliente_db = obter_cliente_por_id(cliente_id)
    assert cliente_db is None

def test_obter_todos_clientes(cliente_teste):
    cliente_id = inserir_cliente(cliente_teste)
    cliente_teste.id_cliente = cliente_id
    clientes = obter_todos_clientes()
    assert any(c.id_cliente == cliente_id for c in clientes)

def test_obter_cliente_por_nome(cliente_teste):
    cliente_id = inserir_cliente(cliente_teste)
    cliente_teste.id_cliente = cliente_id
    clientes = obter_cliente_por_nome(cliente_teste.nome)
    assert any(c.id_cliente == cliente_id for c in clientes)
