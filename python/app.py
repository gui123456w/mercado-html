"""Servidor web simples para expor API REST usando o banco SQLite.

Rode:
    pip install flask
    python python\app.py

Depois abra no navegador:
    http://127.0.0.1:5000/html/back.html

O HTML faz requisições para:
  - GET /produtos  -> lista todos os produtos
  - POST /produtos -> adiciona produto (JSON)
"""

from flask import Flask, jsonify, request, send_from_directory
from pathlib import Path

from banco import criar_tabelas, adicionar_produto, listar_produtos

ROOT = Path(__file__).resolve().parent.parent
STATIC_HTML_DIR = ROOT / "html"

app = Flask(__name__, static_folder=str(STATIC_HTML_DIR), static_url_path="")

# Garante que as tabelas existam antes de atender requisições
criar_tabelas()


@app.route("/produtos", methods=["GET"])
def api_listar_produtos():
    produtos = listar_produtos()
    # Converte tuplas (id, nome, preco, quantidade) em dict
    return jsonify([
        {"id": p[0], "nome": p[1], "preco": p[2], "quantidade": p[3]}
        for p in produtos
    ])


@app.route("/produtos", methods=["POST"])
def api_adicionar_produto():
    data = request.get_json(force=True)
    nome = data.get("nome")
    preco = float(data.get("preco", 0))
    quantidade = int(data.get("quantidade", 0))

    if not nome or preco < 0 or quantidade < 0:
        return jsonify({"error": "Dados inválidos"}), 400

    id_novo = adicionar_produto(nome, preco, quantidade)
    return jsonify({"id": id_novo}), 201


@app.route("/html/<path:path>")
def serve_html(path: str):
    return send_from_directory(STATIC_HTML_DIR, path)


if __name__ == "__main__":
    app.run(debug=True)
