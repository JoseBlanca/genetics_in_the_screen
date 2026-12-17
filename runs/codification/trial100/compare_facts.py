"""Compare the two blind fact coders of the 100-work trial's phase 1 (the 20 double-coded works).

Gathers each batch's coder 1 (Opus) and coder 2 (Sonnet) files into `compare/facts_p1/c1` and `c2`
(symlinks), then runs the facts round's comparison (`runs/codification/trials/facts/compare_facts.py`)
on them, without the old codings. Writes comparison.json, comparison.md and validation.json there.

Usage: uv run runs/codification/trial100/compare_facts.py [PHASE]  (default 1; in phase 2 the held-out works)
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location("cf", ROOT / "runs/codification/trials/facts/compare_facts.py")
cf = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(spec.origin and Path(spec.origin).parent))
spec.loader.exec_module(cf)


PHASE = int(sys.argv[1]) if len(sys.argv) > 1 else 1


def main():
    plan = json.loads((HERE / "plan.json").read_text())
    agents = [a for a in plan["agents"] if a["stage"] == "facts" and a["phase"] == PHASE]
    twice = {w for a in agents if a["coder"] == 2 for w in a["works"]}  # only works coded twice
    agents = [a for a in agents if set(a["works"]) <= twice]
    out = HERE / f"compare/facts_p{PHASE}"
    works = []
    for a in agents:
        d = out / f"c{a['coder']}"
        d.mkdir(parents=True, exist_ok=True)
        for w in a["works"]:
            src = HERE / "facts" / a["name"] / f"{w}.facts.json"
            link = d / f"{w}.facts.json"
            if link.is_symlink() or link.exists():
                link.unlink()
            link.symlink_to(src)
            if w not in works:
                works.append(w)
    cf.WORKS[:] = works
    # titles come from the database's works list, which knows only the earlier rounds' works
    orig = cf.dc.load_works
    titles = {w["imdb_id"]: w["title"] for w in json.loads((HERE / "works.json").read_text())["works"]}

    def load_works():
        data = orig()
        for w in works:
            data["works"].setdefault(w, {"title": titles[w]})
        return data
    cf.dc.load_works = load_works
    res = cf.run(out, ["c1", "c2"], with_old=False)
    (out / "validation.json").write_text(json.dumps(res["validation"], indent=1, ensure_ascii=False) + "\n")
    (out / "comparison.json").write_text(json.dumps(cf.jsonable(res), indent=1, ensure_ascii=False) + "\n")
    (out / "comparison.md").write_text(cf.to_md(res))
    for p, g in res["agreement"].items():
        print(p, {k: v["value"] for k, v in g.items()})


if __name__ == "__main__":
    main()
