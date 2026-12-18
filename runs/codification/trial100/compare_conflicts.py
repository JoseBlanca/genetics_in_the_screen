"""Compare the conflicts analysts of the 100-work trial's phase 1: sheet A against sheet B.

Gathers each batch's two analysts per sheet into `compare/conflicts_p1/{A1,A2,B1,B2}` (symlinks),
and the adjudicated codings into `{AJ,BJ}`, then runs the conflicts rounds' comparison
(`runs/codification/trials/compare_conflicts.py`) on them: reliability within each sheet,
convergence across the sheets, informativeness. A second run compares the two adjudicated sets
(`compare/conflicts_p1_adjudicated/`).

In phase 2 (one sheet, B) every batch has two analysts: they go to `compare/conflicts_p2/{B1,B2}`
and the adjudicated codings to `compare/conflicts_p2_adjudicated/B1` (validation only).

Usage: uv run runs/codification/trial100/compare_conflicts.py [PHASE]  (default 1)
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def link(dst_dir: Path, src: Path):
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / src.name
    if dst.is_symlink() or dst.exists():
        dst.unlink()
    if src.exists():
        dst.symlink_to(src)


PHASE = int(sys.argv[1]) if len(sys.argv) > 1 else 1


def track(a):
    return "B" if a["track"] == "chosen" else a["track"]


def main():
    plan = json.loads((HERE / "plan.json").read_text())
    agents = [a for a in plan["agents"] if a["phase"] == PHASE]
    facts = {w: HERE / "facts" / a["name"] / f"{w}.facts.json"
             for a in agents if a["stage"] == "facts" and a["coder"] == 1 for w in a["works"]}
    out, out_adj = HERE / f"compare/conflicts_p{PHASE}", HERE / f"compare/conflicts_p{PHASE}_adjudicated"
    for a in agents:
        if a["stage"] != "conflicts":
            continue
        name = f"{track(a)}{a['coder']}" if a["coder"] != "adjudicator" else f"{track(a)}1"
        dest = out / name if a["coder"] != "adjudicator" else out_adj / name
        for w in a["works"]:
            link(dest, HERE / "conflicts" / track(a) / a["name"] / f"{w}.conflicts.json")
    works = [{"imdb_id": w, "facts": str(p)} for w, p in facts.items()]
    wfile = HERE / f"compare/conflicts_p{PHASE}_works.json"
    wfile.write_text(json.dumps({"anchors": [], "rounds": [works]}, indent=1) + "\n")
    script = ROOT / "runs/codification/trials/compare_conflicts.py"
    for d in (out, out_adj):
        subprocess.run([sys.executable, str(script), str(d), "--works", str(wfile), "--round", "1"], check=True)


if __name__ == "__main__":
    main()
