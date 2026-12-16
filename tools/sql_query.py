import os
import sqlite3
from pathlib import Path

MAX_ROWS = 25


def db_path():
    default = Path(__file__).resolve().parent.parent / "data" / "fieldnotes.db"
    return os.environ.get("FIELDNOTES_DB", str(default))


def run(sql):
    conn = sqlite3.connect(f"file:{db_path()}?mode=ro", uri=True)
    try:
        cur = conn.execute(sql)
        columns = [d[0] for d in cur.description or []]
        rows = cur.fetchmany(MAX_ROWS + 1)
    except sqlite3.Error as e:
        return {"error": str(e)}
    finally:
        conn.close()
    return {
        "columns": columns,
        "rows": [list(r) for r in rows[:MAX_ROWS]],
        "truncated": len(rows) > MAX_ROWS,
    }
