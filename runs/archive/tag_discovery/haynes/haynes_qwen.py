"""Code the Haynes pilot characters with the local model (second coder).

Usage (from the project root): uv run agents/tag_discovery/haynes/haynes_qwen.py
Reads brief.md and input.json next to this script; writes qwen.json (resumable).
"""
import json, re, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TYPES = ["alchemist", "stupid_virtuoso", "romantic", "heroic_adventurer", "helpless", "idealist", "none", "not_scientist"]
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["types", "other", "why"],
          "properties": {"types": {"type": "array", "items": {"enum": TYPES}}, "other": {"type": "string"},
                         "why": {"type": "string"}}}
brief = (HERE / "brief.md").read_text()
brief = brief.split("## Material")[0]  # the coder gets the dossier inline; no file access
system = ("You code one fictional character with Haynes's scientist types. Follow these instructions; answer in JSON "
          "with 'types' (list of codes), 'other' (\"\" or 3-8 words) and 'why' (one sentence).\n\n" + brief)
out_path = HERE / "qwen.json"
out = json.loads(out_path.read_text()) if out_path.exists() else {}
for c in json.load(open(HERE / "input.json")):
    if c["key"] in out:
        continue
    dossier = re.sub(r"^<!--.*?-->\n", "", (ROOT / "data/dossiers" / f"{c['id']}.md").read_text())
    user = f"Title: {c['title']} ({c['year']})\nCharacter: {c['name']}\nProject note: {c['note']}\n\nDossier:\n{dossier}"
    body = {"model": "qwen/qwen3.6-27b", "temperature": 0.2, "messages": [{"role": "system", "content": system},
            {"role": "user", "content": user}],
            "response_format": {"type": "json_schema", "json_schema": {"name": "haynes", "strict": True, "schema": SCHEMA}}}
    req = urllib.request.Request("http://localhost:1234/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            m = json.load(r)["choices"][0]["message"]
        out[c["key"]] = json.loads(m.get("content") or m.get("reasoning_content") or "")
    except Exception as exc:
        print(c["key"], "FAILED", exc, flush=True); continue
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(c["key"], c["name"], out[c["key"]]["types"], flush=True)
print(len(out), "coded")
