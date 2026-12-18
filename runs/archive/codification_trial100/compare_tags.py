"""Compare the tag coders of the 100-work trial's phase 1: sheet A against sheet B.

Gathers each batch's two coders per sheet into `compare/tags_p1/{A1,A2,B1,B2}` (symlinks; c1 is
Sonnet, c2 Haiku), writes the derived tags of the Opus fact coding (from the facts comparison's
profiles) into `compare/tags_p1/derived/`, and runs the tags trial's comparison
(`runs/codification/trials/tags/compare_tags.py`): α per tag within each sheet and across, and the
calibration of the derived tags against the hand values.

Usage: uv run runs/codification/trial100/compare_tags.py   (after compare_facts.py)
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    plan = json.loads((HERE / "plan.json").read_text())
    out = HERE / "compare/tags_p1"
    for a in plan["agents"]:
        if a["stage"] != "tags" or a["phase"] != 1:
            continue
        d = out / f"{a['track']}{a['coder']}"
        d.mkdir(parents=True, exist_ok=True)
        for w in a["works"]:
            src = HERE / "tags" / a["track"] / a["name"] / f"{w}.tags.json"
            dst = d / src.name
            if dst.is_symlink() or dst.exists():
                dst.unlink()
            if src.exists():
                dst.symlink_to(src)
    facts_cmp = json.loads((HERE / "compare/facts_p1/comparison.json").read_text())
    der = out / "derived"
    der.mkdir(parents=True, exist_ok=True)
    for w, prof in facts_cmp["profiles"]["c1"].items():
        (der / f"{w}.tags.json").write_text(json.dumps({"imdb_id": w, "tags": prof["tags"]}, indent=1) + "\n")
    subprocess.run([sys.executable, str(ROOT / "runs/codification/trials/tags/compare_tags.py"), str(out),
                    "--derived", str(der), "--tag-list", str(ROOT / "runs/codification/trials/tags/tag_list.json")],
                   check=True)


if __name__ == "__main__":
    main()
