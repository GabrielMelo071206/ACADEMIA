import pytest
from data.model.plano_model import Plano
from data.repo.plano_repo import (
    inserir_plano,
    alterar_plano,
    excluir_plano,
    obter_plano_por_id,
    obter_todos_planos
)

@pytest.fixture
def plano_teste():
    return Plano(
        id_plano=None,
        nome="Plano Premium",
        preco=10,
        tipo_plano="Mensal",
        duracao=30
    )

def test_inserir_plano(plano_teste):
    plano_id = inserir_plano(plano_teste)
    assert plano_id is not None
    plano_teste.id_plano = plano_id

def test_obter_plano_por_id(plano_teste):
    plano_id = inserir_plano(plano_teste)
    plano_teste.id_plano = plano_id
    plano_db = obter_plano_por_id(plano_id)
    assert plano_db is not None
    assert plano_db.nome == plano_teste.nome
    assert plano_db.tipo_plano == plano_teste.tipo_plano
    assert plano_db.duracao == plano_teste.duracao

def test_alterar_plano(plano_teste):
    plano_id = inserir_plano(plano_teste)
    plano_teste.id_plano = plano_id
    # Alterando dados do plano
    plano_teste.nome = "Plano Standard"
    plano_teste.tipo_plano = "Anual"
    plano_teste.duracao = 365
    resultado = alterar_plano(plano_teste)
    assert resultado is True
    plano_db = obter_plano_por_id(plano_id)
    assert plano_db.nome == "Plano Standard"
    assert plano_db.tipo_plano == "Anual"
    assert plano_db.duracao == 365

def test_excluir_plano(plano_teste):
    plano_id = inserir_plano(plano_teste)
    resultado = excluir_plano(plano_id)
    assert resultado is True
    plano_db = obter_plano_por_id(plano_id)
    assert plano_db is None

def test_obter_todos_planos(plano_teste):
    plano_id = inserir_plano(plano_teste)
    plano_teste.id_plano = plano_id
    planos = obter_todos_planos()
    assert any(p.id_plano == plano_id for p in planos)
