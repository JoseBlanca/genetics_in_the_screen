"""What each coder opened, from its session's transcript: anything but its prompt, sheets, dossiers and own folder is listed. Run: uv run runs/beings/private/audit_reads.py val|main"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "runs/beings" / sys.argv[1]
SESSIONS = Path.home() / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
bad = 0
for log in sorted((RUN / "logs").glob("*.json")):
    agent = log.stem
    session = json.loads(log.read_text(encoding="utf-8"))["session_id"]
    own = f"runs/beings/{sys.argv[1]}/coders/{agent}"
    sheets = json.loads((ROOT / own / "works.json").read_text(encoding="utf-8"))["sheets"]
    allowed = re.compile("|".join([r"works/dossiers/[\w./-]+\.md$", re.escape(f"runs/beings/{sys.argv[1]}/rendered/beings/{agent}.md") + "$", re.escape(own) + "(/|$)", *[rf"runs/beings/coder/{s}\.md$" for s in sheets]]))
    seen, odd, dossiers = 0, [], set()
    for line in (SESSIONS / f"{session}.jsonl").read_text(encoding="utf-8").splitlines():
        message = json.loads(line).get("message") or {}
        for part in message.get("content") if isinstance(message.get("content"), list) else []:
            if part.get("type") != "tool_use":
                continue
            seen += 1
            what = part["input"].get("file_path") or part["input"].get("command") or json.dumps(part["input"])
            what = what.replace(f"{ROOT}/", "")
            if "works/dossiers/" in what:
                dossiers.add(what)
            fine = allowed.match(what) if "file_path" in part["input"] else re.fullmatch(rf"uv run runs/beings/coder/check\.py {re.escape(own)}/?", what.strip())
            if not fine:
                odd.append(f"{part['name']}: {what[:160]}")
    bad += bool(odd) or not seen
    print(f"{agent}: {seen} calls, {len(dossiers)} dossiers" + "".join(f"\n   outside its files: {o}" for o in odd))
sys.exit(bool(bad))
