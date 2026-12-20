"""
app.py — EXEMPLO VULNERÁVEL (uso didático, só em laboratório).

Este login monta a query SQL concatenando o que o usuário digitou.
É uma falha de SQL Injection PROPOSITAL, criada para o GuardAI analisar.
NÃO use este padrão em produção. A versão corrigida está em app_fixed.py.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cur.execute("INSERT INTO users (username, password) VALUES ('admin', 's3nh4_forte')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    cur = conn.cursor()
    # ⚠️ VULNERÁVEL: entrada do usuário concatenada direto na query.
    query = "SELECT * FROM users WHERE username = '" + usuario + "' AND password = '" + senha + "'"
    print("Query executada:", query)
    cur.execute(query)
    return cur.fetchone()


if __name__ == "__main__":
    conn = criar_banco()

    # Login legítimo
    print("Tentativa legítima:", login(conn, "admin", "s3nh4_forte"))

    # Entrada maliciosa que quebra a lógica da query e burla a autenticação
    print("Tentativa com injeção:", login(conn, "admin' OR '1'='1", "qualquer"))
