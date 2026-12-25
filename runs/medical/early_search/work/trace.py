"""Scratch: in which saved search output does each id appear, and with which query."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for path in sorted(HERE.glob("*.jsonl")):
    for line in open(path, encoding="utf-8"):
        for i in sys.argv[1:]:
            if '"' + i + '"' in line:
                r = json.loads(line)
                print(i, path.name, str(dict((k, v) for k, v in r.items() if len(str(v)) < 260))[:600])
