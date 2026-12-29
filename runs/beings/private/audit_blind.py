"""Second audit: the coders turned out to have a shell wider than the checker, so every command and every result is searched. Lists (1) any mention, in a call, of a folder they must not see,
of another coder's folder or of the sheet they were not given; (2) any search or listing that can reach beyond the dossiers; (3) any result holding text that only the forbidden files have;
(4) dossiers of works that are not theirs. Run: uv run runs/beings/private/audit_blind.py val|main"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
run = sys.argv[1]
RUN = ROOT / "runs/beings" / run
SESSIONS = Path.home() / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
FOLDERS = r"(?<![\w/])(docs|results|site|code|agents|cache|source_data)/|works/(entries|codings|images|sources)|runs/(?!beings/)|beings/(private|results|val/logs|main/logs)|being_pilot|\.claude|memory|MEMORY|HANDOFF|jsonl"
WIDE = r"\b(grep|rg|find|git|curl|locate|mdfind)\b|ls -[a-zA-Z]*R|\*\*"
TELLTALE = r"judge-?ments\.json|MV-dignity|MT-C1|kappa|hypothes|emancipat|Main measure|never for coders|borne_out|warnings\.json|portrayal_reason"
total = {}
for log in sorted((RUN / "logs").glob("*.json")):
    agent = log.stem
    session = json.loads(log.read_text(encoding="utf-8"))["session_id"]
    mine = json.loads((RUN / "coders" / agent / "works.json").read_text(encoding="utf-8"))
    sheets, others = set(mine["sheets"]), {p.name for p in (RUN / "coders").iterdir()} - {agent}
    not_given = {"standing", "events"} - sheets
    text = json.dumps(mine)
    found, n = [], 0
    for line in (SESSIONS / f"{session}.jsonl").read_text(encoding="utf-8").splitlines():
        message = json.loads(line).get("message") or {}
        for part in message.get("content") if isinstance(message.get("content"), list) else []:
            if part.get("type") == "tool_use":
                n += 1
                what = (json.dumps(part["input"], ensure_ascii=False) if part["name"] not in {"Write", "Edit"} else part["input"].get("file_path", "")).replace(f"{ROOT}/", "").replace(str(ROOT), "")
                head = what if part["name"] != "Bash" else part["input"].get("command", "").replace(f"{ROOT}/", "").replace(str(ROOT), "")
                for label, pattern in (("forbidden", FOLDERS), ("wide", WIDE)):
                    for m in re.finditer(pattern, head):
                        found.append(f"{label}: {part['name']}: ...{head[max(0, m.start() - 60):m.end() + 60]!r}")
                found += [f"another coder: {o}" for o in others if re.search(rf"{re.escape(o)}(?![\w-])", head)]
                found += [f"a sheet not given: {s}" for s in not_given if f"coder/{s}.md" in head]
                found += [f"a dossier not its own: {d}" for d in re.findall(r"dossiers/(?:episodes/)?(tt\d+)", head) if d not in text]
            elif part.get("type") == "tool_result":
                body = json.dumps(part.get("content"), ensure_ascii=False)
                found += [f"in a result: {m.group()} ...{body[max(0, m.start() - 60):m.end() + 60]!r}" for m in re.finditer(TELLTALE, body)]
    found = list(dict.fromkeys(found))
    print(f"{agent}: {n} calls, {len(found)} to look at" + "".join(f"\n   {f}" for f in found))
