"""Give a third reader the two coders' answers for one work, once their own first answer is written and valid.
Run: uv run runs/treatments/round/reveal.py <folder of the third reader> <imdb_id>"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

from answers import find_coder, read_json, write_json
from check import find_problems


def main():
    folder, i = Path(sys.argv[1]), sys.argv[2]
    stage, run = "view" if "view" in folder.name else "facts", folder.parents[1]
    if i not in re.findall(r"^- (tt\d+)", (folder / "works.md").read_text(encoding="utf-8"), re.M):
        sys.exit(f"{i} is not one of your works")
    seen = folder / "revealed.json"
    log = read_json(seen) if seen.exists() else {}
    first = folder / f"{i}.first.json"
    if i in log:  # An agent that failed is launched again in the same folder: its recorded first answer stands.
        shutil.copy(folder / f"recorded/{i}.first.json", first)
        print(f"{i}: a first answer was already recorded and is back in {first.name}; do not change it, and go on from step C")
        return
    if not first.exists():
        sys.exit(f"write {first.name} first")
    try:
        bad = find_problems(read_json(first), i, run / "packets" / i, stage)
    except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
        bad = [f"not in the sheet's format ({type(error).__name__}: {error})"]
    if bad:
        sys.exit("fix your first answer:\n" + "\n".join(bad))
    (folder / "recorded").mkdir(exist_ok=True)
    shutil.copy(first, folder / f"recorded/{first.name}")
    for c in "12":
        shutil.copy(find_coder(run, stage, c, i), folder / f"{i}.coder{c}.json")
    write_json(seen, log | {i: hashlib.sha256(first.read_bytes()).hexdigest()})
    print(f"ok: {i}.coder1.json and {i}.coder2.json are in your folder")


if __name__ == "__main__":
    main()
