CRIAR_TABELA_PLANO = """
CREATE TABLE IF NOT EXISTS plano (
    id_plano     INTEGER PRIMARY KEY AUTOINCREMENT,
    nome         TEXT    NOT NULL,
    tipo_plano   TEXT    NOT NULL,
    duracao      INTEGER NOT NULL,
    preco        INTEGER NOT NULL

);
"""

INSERIR_PLANO = """
INSERT INTO plano (
    nome, tipo_plano, duracao, preco)
    VALUES (?, ?, ?, ?);
"""

ALTERAR_PLANO = """
UPDATE plano
SET nome = ?, tipo_plano = ?, duracao = ?, preco = ?
WHERE id_plano = ?;
"""

EXCLUIR_PLANO = """
DELETE FROM plano
WHERE id_plano = ?;
"""

OBTER_PLANO_POR_ID = """
SELECT 
    id_plano,
    nome,
    tipo_plano,
    duracao,
    preco
FROM plano
WHERE id_plano = ?;
"""

OBTER_TODOS_PLANOS = """
SELECT 
    id_plano,
    nome,
    tipo_plano,
    duracao,
    preco
FROM plano
ORDER BY nome;
"""
