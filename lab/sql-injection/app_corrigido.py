import sqlite3


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (usuario TEXT PRIMARY KEY, senha TEXT NOT NULL)"
    )
    conexao.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("aluna", "senha-ficticia"),
    )
    return conexao


def autenticar(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    consulta = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?"
    # O SQLite trata os parâmetros como dados, não como parte do comando SQL.
    return conexao.execute(consulta, (usuario, senha)).fetchone() is not None


def main() -> None:
    conexao = criar_banco()
    try:
        print("Login válido:", autenticar(conexao, "aluna", "senha-ficticia"))
        print("Senha incorreta:", autenticar(conexao, "aluna", "incorreta"))

        # Mesma entrada da demonstração vulnerável, aplicada apenas localmente.
        usuario_injetado = "' OR 1=1 -- "
        print("Entrada SQLi:", autenticar(conexao, usuario_injetado, ""))
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
