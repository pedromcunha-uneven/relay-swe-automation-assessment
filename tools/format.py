import json


def _cell(value):
    return "NULL" if value is None else str(value)


def _note_line(row):
    meta = [row.get("created_at", "")[:10]]
    if row.get("customer"):
        meta.append(row["customer"])
    if row.get("source"):
        meta.append(row["source"])
    if "score" in row:
        meta.append(f"score {row['score']:.2f}")
    return f"{row['id']} ({', '.join(meta)}): {row['text']}"


def render(tool_name, raw_result):
    if "error" in raw_result:
        return f"ERROR: {raw_result['error']}"

    if tool_name == "sql_query":
        rows = raw_result["rows"]
        lines = [" | ".join(raw_result["columns"])]
        lines += [" | ".join(_cell(v) for v in row) for row in rows]
        lines.append(f"({len(rows)} rows)")
        return "\n".join(lines)

    if tool_name in ("keyword_search", "semantic_search"):
        rows = raw_result["rows"]
        lines = [f"{len(rows)} results."]
        lines += [_note_line(r) for r in rows]
        return "\n".join(lines)

    if tool_name == "capture_note":
        return f"Saved {raw_result['url']}. It appears after the next collector run."

    if tool_name == "open_ticket":
        return f"status={raw_result['status']} ticket={raw_result['ticket']}"

    return json.dumps(raw_result)
