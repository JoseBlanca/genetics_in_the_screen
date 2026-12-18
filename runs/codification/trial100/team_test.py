"""Team test of the conflicts pass: does two analysts plus an adjudicator agree more than one analyst?

Two independent teams (T1, T2) code the same 10 works (batches b08 and b14 of phase 2) with the
revised sheet B, each as two analysts (a1 Opus, a2 Sonnet) and an adjudicator (Opus). The prompts
are the phase-2 analyst and adjudicator prompts with the agent name, the output folder and the
analysts' files changed; the analysts stay blind to the trial's earlier codings of these works.

    uv run runs/codification/trial100/team_test.py render    # → team_test/rendered/
    uv run runs/codification/trial100/team_test.py compare   # after the four adjudicators

`compare` runs the conflicts comparison on the four analysts (T1a1, T1a2, T2a1, T2a2: single coders
within and across teams, same and different models) and on the two adjudicated codings (T1 vs T2).
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / "team_test"
REL = "runs/codification/trial100"
BATCHES = ["b08", "b14"]
TEAMS = ["T1", "T2"]
MODELS = {"a1": "opus", "a2": "sonnet", "adj": "opus"}


def name(team, b, role):
    return f"team-{team}-{b}-{role}"


def render():
    dest = OUT / "rendered"
    dest.mkdir(parents=True, exist_ok=True)
    for team in TEAMS:
        for b in BATCHES:
            src_an = (HERE / f"rendered/conflicts/conf-p2-{b}-chosen-c1.md").read_text()
            src_adj = (HERE / f"rendered/conflicts/conf-p2-{b}-chosen-adj.md").read_text()
            for role in ("a1", "a2"):
                n = name(team, b, role)
                text = src_an.replace(f"conf-p2-{b}-chosen-c1", n) \
                    .replace(f"{REL}/conflicts/B/{n}", f"{REL}/team_test/{n}")
                (OUT / n / "scratch").mkdir(parents=True, exist_ok=True)
                (dest / f"{n}.md").write_text(text)
                print(f"{n}: model {MODELS[role]}")
            n = name(team, b, "adj")
            text = src_adj.replace(f"conf-p2-{b}-chosen-adj", n) \
                .replace(f"{REL}/conflicts/B/{n}", f"{REL}/team_test/{n}")
            for k, role in (("c1", "a1"), ("c2", "a2")):
                text = text.replace(f"{REL}/conflicts/B/conf-p2-{b}-chosen-{k}/",
                                    f"{REL}/team_test/{name(team, b, role)}/")
            assert "conflicts/B/" not in text, n
            (OUT / n / "scratch").mkdir(parents=True, exist_ok=True)
            (dest / f"{n}.md").write_text(text)
            print(f"{n}: model {MODELS['adj']} (after its analysts)")


def link(dst_dir: Path, src: Path):
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / src.name
    if dst.is_symlink() or dst.exists():
        dst.unlink()
    dst.symlink_to(src)


def compare():
    plan = json.loads((HERE / "plan.json").read_text())
    facts = {w: HERE / "facts" / a["name"] / f"{w}.facts.json" for a in plan["agents"]
             if a["stage"] == "facts" and a["phase"] == 2 and a["coder"] == 1
             and a["name"].split("-")[2] in BATCHES for w in a["works"]}
    an, adj = OUT / "compare/analysts", OUT / "compare/adjudicated"
    for team in TEAMS:
        for b in BATCHES:
            for p in (OUT / name(team, b, "a1")).glob("*.conflicts.json"):
                link(an / f"{'P' if team == 'T1' else 'Q'}1", p)
            for p in (OUT / name(team, b, "a2")).glob("*.conflicts.json"):
                link(an / f"{'P' if team == 'T1' else 'Q'}2", p)
            for p in (OUT / name(team, b, "adj")).glob("*.conflicts.json"):
                link(adj / f"{'P' if team == 'T1' else 'Q'}1", p)
    wfile = OUT / "compare/works.json"
    wfile.write_text(json.dumps({"anchors": [], "rounds": [[{"imdb_id": w, "facts": str(p)}
                                                             for w, p in facts.items()]]}, indent=1) + "\n")
    script = ROOT / "runs/codification/trials/compare_conflicts.py"
    for d in (an, adj):
        subprocess.run([sys.executable, str(script), str(d), "--works", str(wfile), "--round", "1"], check=True)
    print("coders: P = team T1, Q = team T2; 1 = Opus analyst, 2 = Sonnet analyst (adjudicated: P1, Q1)")


if __name__ == "__main__":
    {"render": render, "compare": compare}[sys.argv[1]]()
