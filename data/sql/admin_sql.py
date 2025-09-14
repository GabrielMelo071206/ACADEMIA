CRIAR_TABELA = """
CREATE TABLE IF NOT EXISTS administrador (
    id_administrador INTEGER PRIMARY KEY AUTOINCREMENT,
    master BOOLEAN NOT NULL DEFAULT 0
    );
"""

INSERIR = """
INSERT INTO administrador (
    master
) VALUES (?);
"""

ALTERAR = """
UPDATE administrador
SET master=?
WHERE id_administrador=?;
"""

EXCLUIR = """
DELETE FROM administrador
WHERE id_administrador=?;
"""

OBTER_POR_ID = """
SELECT 
    id_administrador, master
FROM administrador
WHERE id_administrador=?;
"""

OBTER_TODOS = """
SELECT 
    id_administrador, master 
FROM administrador
ORDER BY id_administrador;
"""
