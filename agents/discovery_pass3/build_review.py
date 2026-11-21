"""Build review.html (published as an Artifact) from candidates.json."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
cands = json.loads((HERE / "candidates.json").read_text(encoding="utf-8"))
data = json.dumps(cands, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = (HERE / "review_template.html").read_text(encoding="utf-8").replace("__DATA__", data)
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(cands)} candidates")
