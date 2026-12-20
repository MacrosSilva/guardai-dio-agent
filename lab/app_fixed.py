"""
app_fixed.py — VERSÃO CORRIGIDA do app.py.

A correção do SQL Injection é usar CONSULTA PARAMETRIZADA: a entrada do usuário
é passada como parâmetro (?), nunca concatenada no texto da query. Assim o banco
trata a entrada como dado, e não como parte do comando SQL.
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
    # ✅ SEGURO: consulta parametrizada — a entrada vai como dado (?), não como comando.
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cur.execute(query, (usuario, senha))
    return cur.fetchone()


if __name__ == "__main__":
    conn = criar_banco()

    # Login legítimo continua funcionando
    print("Tentativa legítima:", login(conn, "admin", "s3nh4_forte"))

    # A mesma injeção agora falha (retorna None), porque a entrada não altera a query
    print("Tentativa com injeção:", login(conn, "admin' OR '1'='1", "qualquer"))
