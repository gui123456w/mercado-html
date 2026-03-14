"""Exemplo simples de banco de dados com SQLite.

Este script cria um arquivo de banco de dados local (sqlite) e oferece
funções para criar tabelas e inserir/consultar dados.

Uso rápido (no terminal):
    python banco.py

Ele criará/abrirá `mercado.db` no mesmo diretório e mostrará alguns registros.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "mercado.db"


def get_connection() -> sqlite3.Connection:
    """Retorna uma conexão com o banco de dados SQLite."""
    return sqlite3.connect(DB_PATH)


def criar_tabelas() -> None:
    """Cria as tabelas necessárias no banco de dados."""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco REAL NOT NULL,
                quantidade INTEGER NOT NULL
            )
            """
        )
        conn.commit()


def adicionar_produto(nome: str, preco: float, quantidade: int) -> int:
    """Insere um produto no banco de dados e retorna o id gerado."""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)",
            (nome, preco, quantidade),
        )
        conn.commit()
        return cur.lastrowid


def listar_produtos() -> list[tuple[int, str, float, int]]:
    """Retorna uma lista de produtos cadastrados."""
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, nome, preco, quantidade FROM produtos")
        return cur.fetchall()


def main() -> None:
    criar_tabelas()

    # Exemplos de inserção (descomente para adicionar novos registros)
    # adicionar_produto("Arroz", 12.50, 5)
    # adicionar_produto("Feijão", 8.90, 3)
    # adicionar_produto("Macarrão", 4.30, 10)

    produtos = listar_produtos()
    print(f"Banco de dados: {DB_PATH}")
    print("Produtos cadastrados:")
    for prod in produtos:
        print(f"  {prod[0]:>3} - {prod[1]:<15} R$ {prod[2]:.2f} (qtd: {prod[3]})")


if __name__ == "__main__":
    main()
