import pytest
from data.model.admin_model import Administrador
from data.repo.admin_repo import (
    inserir_administrador,
    alterar_administrador,
    excluir_administrador,
    obter_administrador_por_id,
    obter_todos_administradores
)

@pytest.fixture
def admin_teste():
    return Administrador(
        id_administrador=None,
        master=True
    )

def test_inserir_administrador(admin_teste):
    admin_id = inserir_administrador(admin_teste)
    assert admin_id is not None
    admin_teste.id_administrador = admin_id

def test_obter_administrador_por_id(admin_teste):
    admin_id = inserir_administrador(admin_teste)
    admin_teste.id_administrador = admin_id
    admin_db = obter_administrador_por_id(admin_id)
    assert admin_db is not None
    assert admin_db.master == admin_teste.master

def test_alterar_administrador(admin_teste):
    admin_id = inserir_administrador(admin_teste)
    admin_teste.id_administrador = admin_id
    # Alterar o master
    admin_teste.master = False
    resultado = alterar_administrador(admin_teste)
    assert resultado is True
    admin_db = obter_administrador_por_id(admin_id)
    assert admin_db.master == False

def test_excluir_administrador(admin_teste):
    admin_id = inserir_administrador(admin_teste)
    resultado = excluir_administrador(admin_id)
    assert resultado is True
    admin_db = obter_administrador_por_id(admin_id)
    assert admin_db is None

def test_obter_todos_administradores(admin_teste):
    admin_id = inserir_administrador(admin_teste)
    admin_teste.id_administrador = admin_id
    admins = obter_todos_administradores()
    assert any(a.id_administrador == admin_id for a in admins)
