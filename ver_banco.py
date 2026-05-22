from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent / "data" / "redhammer.db"

if not DB_PATH.exists():
    print("Banco ainda não existe. Rode primeiro: python app.py")
    raise SystemExit

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row

rows = conn.execute(
    "SELECT id, criado_em, length(conteudo) AS tamanho FROM site_snapshots ORDER BY id DESC LIMIT 20"
).fetchall()

if not rows:
    print("Nenhum registro salvo ainda.")
else:
    print("Últimos registros salvos:")
    for row in rows:
        print(f"ID: {row['id']} | criado_em: {row['criado_em']} | tamanho: {row['tamanho']} caracteres")

conn.close()
