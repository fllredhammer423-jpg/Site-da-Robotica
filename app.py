from pathlib import Path
from datetime import datetime
import sqlite3

from flask import Flask, jsonify, request, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "data"
DB_PATH = DB_DIR / "redhammer.db"

app = Flask(__name__, static_folder="static", static_url_path="")


def get_connection():
    DB_DIR.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS site_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conteudo TEXT NOT NULL,
                criado_em TEXT NOT NULL
            )
            """
        )
        conn.commit()


@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/status")
def status():
    init_db()
    return jsonify({
        "status": "ok",
        "banco": str(DB_PATH),
        "rota_salvar": "/api/salvar",
        "rota_carregar": "/api/carregar"
    })


@app.post("/api/salvar")
def salvar():
    """
    Recebe o HTML atual do site e salva uma cópia no SQLite local.
    O JavaScript do site chama esta rota com:
    fetch('/api/salvar', { method: 'POST', body: JSON.stringify({ conteudo }) })
    """
    init_db()

    dados = request.get_json(silent=True) or {}
    conteudo = dados.get("conteudo", "")

    if not conteudo.strip():
        return jsonify({"erro": "conteudo vazio"}), 400

    criado_em = datetime.now().isoformat(timespec="seconds")

    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO site_snapshots (conteudo, criado_em) VALUES (?, ?)",
            (conteudo, criado_em)
        )
        conn.commit()
        novo_id = cur.lastrowid

    return jsonify({
        "ok": True,
        "id": novo_id,
        "criado_em": criado_em
    })


@app.get("/api/carregar")
def carregar():
    """
    Devolve o último estado salvo do site.
    """
    init_db()

    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, conteudo, criado_em FROM site_snapshots ORDER BY id DESC LIMIT 1"
        ).fetchone()

    if row is None:
        return jsonify({"conteudo": "", "criado_em": None})

    return jsonify({
        "id": row["id"],
        "conteudo": row["conteudo"],
        "criado_em": row["criado_em"]
    })


@app.get("/api/exportar")
def exportar():
    """
    Exporta todas as versões salvas.
    Abra no navegador: http://IP_DA_RASPBERRY:5000/api/exportar
    """
    init_db()

    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, conteudo, criado_em FROM site_snapshots ORDER BY id DESC"
        ).fetchall()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    init_db()
    print(f"Banco local SQLite: {DB_PATH}")
    print("Site local: http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
