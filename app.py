import os

import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)


def get_connection():
    """Open a DB connection using settings from environment variables."""
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ.get("POSTGRES_DB", "appdb"),
        user=os.environ.get("POSTGRES_USER", "appuser"),
        password=os.environ.get("POSTGRES_PASSWORD", ""),
        connect_timeout=3,
    )


@app.route("/health")
def health():
    # Does not touch the database, so it always works
    return "ok", 200


@app.route("/")
def index():
    """Record a visit and return the total (proves DB + named volume work)."""
    try:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute(
                "CREATE TABLE IF NOT EXISTS visits ("
                "id SERIAL PRIMARY KEY, visited_at TIMESTAMP DEFAULT NOW())"
            )
            cur.execute("INSERT INTO visits DEFAULT VALUES")
            cur.execute("SELECT COUNT(*) FROM visits")
            count = cur.fetchone()[0]
        return jsonify(message="Hello from Docker!", total_visits=count)
    except psycopg2.Error as exc:
        return jsonify(message="Database not reachable", error=str(exc)), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
