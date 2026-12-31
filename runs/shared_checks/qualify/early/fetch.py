"""Fetch the source pages of the early works, through webget, into early/pages/."""

import json
import re
import subprocess
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
FOLDER = ROOT / "runs/shared_checks/qualify"
PAGES = FOLDER / "early/pages"
PAGES.mkdir(exist_ok=True)

for work in json.loads((FOLDER / "early_in.json").read_text()):
    count = 0
    for title in work["titles"]:
        for source in dict.fromkeys(title["sources"]):
            match = re.search(r"https?://.+", source)
            if not match or "themoviedb" in source:
                continue
            url = match[0].strip()
            count += 1
            run = subprocess.run(
                ["uv", "run", "code/webget.py", url, "--max-chars", "400000"],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            error = f"\nERR {run.stderr[-300:]}" if run.returncode else ""
            (PAGES / f"{work['n']:02}_{count}.txt").write_text(f"URL {url}\n{run.stdout}{error}")
            print(work["n"], count, url, len(run.stdout), run.returncode, flush=True)
