"""Re-run the recorded tool calls in traces/ through the code in tools/.

Usage: python replay.py [traces/T1.json ...]

sql_query and keyword_search run live against FIELDNOTES_DB
(default: data/fieldnotes.db). Other tools use the recorded raw_result.
No model is called. The final answers stay as recorded.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from tools import format, keyword_search, sql_query  # noqa: E402

LIVE = {"sql_query": sql_query.run, "keyword_search": keyword_search.run}


def replay(path):
    trace = json.loads(Path(path).read_text())
    print(f"=== {trace['id']}: {trace['question']}")
    changed = 0
    for i, step in enumerate(trace["steps"], 1):
        tool, args = step["tool"], step["args"]
        raw = LIVE[tool](**args) if tool in LIVE else step["raw_result"]
        new = format.render(tool, raw)
        same = new == step["shown_to_model"]
        changed += not same
        print(f"--- step {i}: {tool} {json.dumps(args)} -> {'same' if same else 'changed'}")
        if not same:
            print("recorded:\n" + step["shown_to_model"] + "\nnow:")
        print(new)
    print(f"final answer (recorded): {trace['final_answer']}\n")
    return changed, len(trace["steps"])


def main():
    paths = sys.argv[1:] or sorted(
        (ROOT / "traces").glob("T*.json"), key=lambda p: int(p.stem[1:])
    )
    changed = total = 0
    for path in paths:
        c, t = replay(path)
        changed += c
        total += t
    print(f"{changed} of {total} steps changed")


if __name__ == "__main__":
    main()
