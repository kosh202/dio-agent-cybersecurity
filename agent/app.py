import sqlite3


def fazer_login(usuario, senha):
    conn = sqlite3.connect("banco_de_dados.db")
    try:
        # Valores são enviados separadamente do SQL e tratados como dados.
        resultado = conn.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        ).fetchone()
    finally:
        conn.close()

    return "Acesso Permitido" if resultado else "Acesso Negado"



