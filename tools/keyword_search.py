import sqlite3

from tools.sql_query import db_path


def run(query, limit=10):
    conn = sqlite3.connect(f"file:{db_path()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "SELECT id, created_at, customer, text FROM notes "
            "WHERE text LIKE ? ORDER BY created_at DESC LIMIT ?",
            (f"%{query}%", limit),
        ).fetchall()
    finally:
        conn.close()
    return {"rows": [dict(r) for r in rows]}
