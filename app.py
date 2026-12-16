import os

from dotenv import load_dotenv
from flask import Flask, jsonify, request
import psycopg
from psycopg.rows import dict_row


load_dotenv()
app = Flask(__name__)
app.json.ensure_ascii = False


def connect():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", os.getenv("LOCAL_DB_PORT", "55432"))),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=5,
        row_factory=dict_row,
    )


@app.get("/")
def index():
    return "Hello, DevOps"


@app.get("/notes")
def list_notes():
    with connect() as conn:
        rows = conn.execute("SELECT id, body FROM notes ORDER BY id").fetchall()
    return jsonify(rows)


@app.post("/notes")
def create_note():
    payload = request.get_json(silent=True)
    text = payload.get("body") if isinstance(payload, dict) else None
    if not isinstance(text, str) or not 1 <= len(text.strip()) <= 200:
        return jsonify(error="Поле body має містити від 1 до 200 символів"), 400

    with connect() as conn:
        note = conn.execute(
            "INSERT INTO notes (body) VALUES (%s) RETURNING id, body",
            (text.strip(),),
        ).fetchone()
    return jsonify(note), 201


if __name__ == "__main__":
    app.run(host=os.getenv("APP_BIND", "127.0.0.1"), port=int(os.getenv("APP_PORT", "8060")))
