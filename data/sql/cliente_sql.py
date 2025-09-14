CRIAR_TABELA = """
CREATE TABLE IF NOT EXISTS cliente (
    id_cliente          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome                TEXT    NOT NULL,
    senha               INTEGER NOT NULL,
    tipo_plano          INTEGER    NULL,
    periodo_assinatura  INTEGER    NULL,
    ativo               BOOL    NOT NULL,
    FOREIGN KEY (tipo_plano) REFERENCES plano(id_plano) ON DELETE CASCADE
);
"""

INSERIR_CLIENTE = """
INSERT INTO cliente (
    nome, senha, tipo_plano, periodo_assinatura, ativo
) VALUES (?, ?, ?, ?, ?);
"""

ALTERAR_CLIENTE = """
UPDATE cliente
SET nome=?, senha=?, tipo_plano=?, periodo_assinatura=?, ativo=?
WHERE id_cliente=?;
"""

EXCLUIR_CLIENTE = """
DELETE FROM cliente
WHERE id_cliente=?;
"""

OBTER_CLIENTE_POR_ID = """
SELECT 
    c.id_cliente,
    c.nome,
    c.senha,
    c.tipo_plano,
    c.periodo_assinatura,
    c.ativo
FROM cliente c
WHERE c.id_cliente = ?;
"""

OBTER_TODOS_CLIENTE = """
SELECT 
    c.id_cliente,
    c.nome,
    c.senha,
    c.tipo_plano,
    c.periodo_assinatura,
    c.ativo
FROM cliente c
ORDER BY c.nome;
"""

OBTER_CLIENTE_POR_NOME = """
SELECT 
    c.id_cliente,
    c.nome,
    c.senha,
    c.tipo_plano,
    c.periodo_assinatura,
    c.ativo
FROM cliente c
WHERE c.nome = ?;
"""
