"""Run blind coders, each in a folder of its own OUTSIDE the project that holds only its prompt, its sheets and its dossiers: no shell, no search, no project instructions, no memory.
RUN/agents/<agent>/ is made by the draws (prompt.md, sheets/, files/, task.json). Each is copied out, run, checked (check_v3.py), sent its errors up to twice, and its answers are copied back.
Started again, it skips those already done. Waits while the 5-hour window is at 70% or more; stops at 92% of the week.
Run: uv run runs/beings/private/blind.py RUN [PATTERN]     e.g. runs/beings/val2 'standing-*'"""
import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from check_v3 import check_folder

ROOT = Path(__file__).resolve().parents[3]
OUTSIDE = Path("/private/tmp/claude-501/s/306628603097/scratchpad/blind")
WAVE, MODEL, MAX_5H, MAX_WEEK, TRIES = 5, "opus", 70, 92, 3
START = "Read the file prompt.md in this folder and follow it exactly: it is your whole task and the only instructions you have."


def get_usage():
    u = json.loads(subprocess.run([ROOT / "runs/codification/batch4/usage_now.sh"], capture_output=True, text=True, check=True, timeout=120, cwd=ROOT).stdout)
    return u["five_hour"]["used_percentage"], u["seven_day"]["used_percentage"]


def call(cwd, text, resume=None):
    command = ["claude", "-p", text, "--model", MODEL, "--output-format", "json", "--permission-mode", "acceptEdits", "--safe-mode", "--restricted", "--strict-mcp-config", "--tools", "Read", "Write", "Edit"]
    if resume:
        command += ["--resume", resume]
    done = subprocess.run(command, capture_output=True, text=True, check=False, timeout=3600, cwd=cwd, stdin=subprocess.DEVNULL)
    if done.returncode:
        return {"failed": done.returncode, "said": (done.stdout + done.stderr)[-1500:]}
    return json.loads(done.stdout)


def audit(session, cwd):
    """Every file the coder opened or wrote outside its folder, and any tool but the three."""
    log = Path.home() / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(cwd)) / f"{session}.jsonl"
    odd, n = [], 0
    for line in log.read_text(encoding="utf-8").splitlines():
        content = (json.loads(line).get("message") or {}).get("content")
        for part in content if isinstance(content, list) else []:
            if part.get("type") == "tool_use":
                n += 1
                path = Path(part["input"].get("file_path", "/"))
                if part["name"] not in {"Read", "Write", "Edit"} or not (cwd / path).resolve().is_relative_to(cwd.resolve()):
                    odd.append(f"{part['name']} {json.dumps(part['input'])[:150]}")
    return n, odd


def run_agent(folder):
    cwd = OUTSIDE / folder.parents[1].name / folder.name
    if cwd.exists():
        shutil.rmtree(cwd)
    shutil.copytree(folder, cwd)
    (cwd / "answers").mkdir(exist_ok=True)
    said, logs, errors = START, [], ["not run"]
    session = None
    for _ in range(TRIES):
        log = call(cwd, said, session)
        logs.append(log)
        if "failed" in log:
            break
        session = log["session_id"]
        errors = check_folder(cwd)
        if not errors:
            break
        said = ("The format check of your answers found these errors. Correct them by your sheet. If an error asks for a change of an answer that you think right, change what the sheet says and note it in answers/feedback.md.\n"
                + "\n".join(errors[:80]))
    n, odd = audit(session, cwd) if session else (0, ["no session"])
    record = {"agent": folder.name, "errors": errors, "calls": n, "outside_its_files": odd, "rounds": len(logs), "cost": sum(x.get("total_cost_usd", 0) for x in logs[-1:]), "costs": [x.get("total_cost_usd") for x in logs],
              "minutes": sum(x.get("duration_ms", 0) for x in logs) / 60000, "said": logs[-1].get("result", logs[-1].get("said")), "session": session}
    if session and not errors:
        shutil.copytree(cwd / "answers", folder / "answers", dirs_exist_ok=True)
    (folder / "log.json").write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return record


def main():
    run = ROOT / sys.argv[1]
    waiting = [f for f in sorted((run / "agents").glob(sys.argv[2] if len(sys.argv) > 2 else "*")) if not (f / "answers").exists()]
    failed = 0
    while waiting and not failed:
        five, week = get_usage()
        print(f"5h {five}%, week {week}%, {len(waiting)} waiting", flush=True)
        if week >= MAX_WEEK:
            sys.exit("STOPPED: the week is nearly used")
        if five >= MAX_5H:
            time.sleep(600)
            continue
        wave, waiting = waiting[:WAVE], waiting[WAVE:]
        with ThreadPoolExecutor(WAVE) as pool:
            for r in pool.map(run_agent, wave):
                failed += bool(r["errors"] or r["outside_its_files"])
                print(f"{r['agent']}: {r['rounds']} rounds, cost {r['costs']}, {r['minutes']:.1f} min, {r['calls']} calls, errors {r['errors'][:5]}, outside {r['outside_its_files'][:3]}", flush=True)
    print("usage at the end: 5h {}%, week {}%".format(*get_usage()))
    sys.exit("STOPPED: a coder failed or left its folder" if failed else 0)


if __name__ == "__main__":
    main()
