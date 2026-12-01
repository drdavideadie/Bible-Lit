"""Rebuild index.html from src/template.html and src/weeks.json.
Run from the repo root:  python3 src/build.py
After changing the app, also bump VERSION in sw.js so installed apps refresh."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
t = (root / "src/template.html").read_text()
weeks = json.loads((root / "src/weeks.json").read_text())
data = json.dumps([[w["title"], w["read"], w["watch"], w["days"]] for w in weeks],
                  ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
(root / "index.html").write_text(t.replace("/*DATA*/", data))
print("index.html rebuilt")
