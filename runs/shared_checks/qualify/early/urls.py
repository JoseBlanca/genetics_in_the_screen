"""List what was fetched, read as subtitles and searched, from the session transcript."""

import json
import re
import sys
from pathlib import Path

results = {}
calls = {}
for line in Path(sys.argv[1]).open():
    record = json.loads(line)
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, list):
        continue
    for block in content:
        if not isinstance(block, dict):
            continue
        if block.get("type") == "tool_use":
            calls[block["id"]] = block["input"]
        elif block.get("type") == "tool_result":
            results[block["tool_use_id"]] = json.dumps(block.get("content"), ensure_ascii=False)
for key, call in calls.items():
    result = results.get(key, "")
    if "query" in call and "mode" in call:
        print("WS |", call["query"][:110])
    command = call.get("command", "")
    if "webget.py" in command:
        for url in re.findall(r"https?://[^\s\"';|]+", command):
            print("GET", "FAIL" if "ERROR fetching" in result or "Traceback" in result else "ok", len(result), url)
    if "show.py" in command or "subtitle_corpus" in command:
        print("SHOW", command.replace("runs/shared_checks/qualify/early/", "")[:200])
print()
for page in sorted(Path("runs/shared_checks/qualify/early/pages").iterdir()):
    text = page.read_text()
    print(page.name, len(text), text[:110].replace("\n", " "))
