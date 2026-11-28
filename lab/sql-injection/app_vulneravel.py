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
    # Vulnerabilidade: os valores recebidos são concatenados diretamente no SQL.
    consulta = (
        "SELECT 1 FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )
    return conexao.execute(consulta).fetchone() is not None


def main() -> None:
    conexao = criar_banco()
    try:
        print("Login válido:", autenticar(conexao, "aluna", "senha-ficticia"))
        print("Senha incorreta:", autenticar(conexao, "aluna", "incorreta"))

        # Entrada de demonstração aplicada somente ao banco local em memória.
        usuario_injetado = "' OR 1=1 -- "
        print("Entrada SQLi:", autenticar(conexao, usuario_injetado, ""))
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
