"""Run the sheet-B derivation on the 100 settled trial works and write derived/summary.md.

Settled inputs:
- phase 1: the chosen-adjudicator conflicts and judgements (team redo), facts of coder 1;
- phase 2: the revised (-rev) conflicts and judgements, facts of coder 1;
- Heroes (tt0813715): heroes_split/r26, which replaces the driver's files.

Output: derived/c (conflicts links), derived/j (judgements links, <id>.derived.json,
derive_report_B.json), derived/works.json, derived/summary.md.
With --batch2: the second revision batch's outputs (batch2/<agent>/) replace the judgements, and its
revised fact files the facts, where present; output in derived_b2/. With --batch3: also the third
batch and the curator's corrections (batch3/); output in derived_final/.
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "runs/codification/trials/judgements"))
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_common as C  # noqa: E402
import derive_portrayal as D  # noqa: E402

HEROES = "tt0813715"
OUT = HERE / "derived"


def link(src, dst):
    if not src.exists():
        raise SystemExit(f"missing input: {src}")
    if dst.exists() or dst.is_symlink():
        dst.unlink()
    dst.symlink_to(os.path.relpath(src, dst.parent))


def settled():
    """{imdb_id: (phase, facts, conflicts, judgements)}"""
    plan = json.loads((HERE / "plan.json").read_text())
    out = {}
    for phase in (1, 2):
        ag = [a for a in plan["agents"] if a["phase"] == phase]
        facts = {w: HERE / "facts" / a["name"] / f"{w}.facts.json"
                 for a in ag if a["stage"] == "facts" and a["coder"] == 1 for w in a["works"]}
        conf, judg = {}, {}
        for a in ag:
            if a["coder"] != "adjudicator" or a["stage"] not in ("conflicts", "judgements"):
                continue
            if phase == 1:
                if "chosen" not in a["name"]:
                    continue
                folder = HERE / f"{a['stage']}/B" / a["name"]
            else:
                folder = HERE / f"{a['stage']}/B" / (a["name"].removesuffix("-adj") + "-rev")
            for w in a["works"]:
                (conf if a["stage"] == "conflicts" else judg)[w] = folder / f"{w}.{a['stage']}.json"
        for w in judg:
            out[w] = (phase, facts[w], conf[w], judg[w])
    h = HERE / "heroes_split/r26"
    out[HEROES] = (2, h / f"facts/{HEROES}.facts.json", h / f"conflicts/{HEROES}.conflicts.json",
                   h / f"judgements/{HEROES}.judgements.json")
    return out


def batch2(works):
    """Swap in the second revision batch's judgements (and revised facts) where present."""
    plan = json.loads((HERE / "batch2/plan.json").read_text())
    missing = []
    for a in plan:
        d = HERE / "batch2" / a["name"]
        for w in a["works"]:
            j = d / f"{w}.judgements.json"
            if not j.exists():
                missing.append(w)
                continue
            f = d / f"{w}.facts.json"
            phase, f0, c, _ = works[w]
            works[w] = (phase, f if f.exists() else f0, c, j)
    if missing:
        print(f"batch2: no output yet for {len(missing)} works; their earlier files are used")
    return works


def batch3(works):
    """Overlay the third batch (batch3/batch3-bNN/, then batch3/curator/), then the cleanup
    (batch4/batch4-b01/: leftover ordinary cures and directions; batch4/batch4-b02/: check gaps)."""
    dirs = (sorted((HERE / "batch3").glob("batch3-b*")) + [HERE / "batch3/curator"]
            + [HERE / "batch4/batch4-b01", HERE / "batch4/batch4-b02"])
    for d in dirs:
        for j in d.glob("*.judgements.json"):
            w = j.name.split(".")[0]
            phase, f0, c, _ = works[w]
            f = d / f"{w}.facts.json"
            works[w] = (phase, f if f.exists() else f0, c, j)
    return works


def rating_status(w):
    """Decision 32 (curator, 2026-12-18): a work filed only under nature versus nurture (with or
    without forensics) gets no portrayal of genetics; its stance is in the entry's scope. Works with
    no scope group are out of the database. Returns the label to show, or "" for a rated work."""
    scope = json.loads((ROOT / f"works/entries/{w}.json").read_text())["scope"]
    groups = set(scope["groups"])
    if not groups:
        return "out of scope"
    if groups <= {"nature_nurture", "forensics"}:
        return f"not rated (nature vs nurture: {scope['nature_nurture']})"
    return ""


def main():
    global OUT
    use_b2 = "--batch2" in sys.argv
    works = settled()
    if use_b2 or "--batch3" in sys.argv:
        works = batch2(works)
        OUT = HERE / "derived_b2"
    if "--batch3" in sys.argv:
        works = batch3(works)
        OUT = HERE / "derived_final"
    titles = {w["imdb_id"]: w["title"] for w in json.loads((HERE / "works.json").read_text())["works"]}
    cdir, jdir = OUT / "c", OUT / "j"
    cdir.mkdir(parents=True, exist_ok=True)
    jdir.mkdir(parents=True, exist_ok=True)
    for w, (_, _, c, j) in works.items():
        link(c, cdir / c.name)
        link(j, jdir / j.name)
    wf = OUT / "works.json"
    wf.write_text(json.dumps({"anchors": [], "round1": sorted(works), "works": {
        w: {"imdb_id": w, "title": titles[w], "facts": str(f.relative_to(ROOT))}
        for w, (_, f, _, _) in works.items()}}, indent=1) + "\n")
    C.CONFLICTS_DIR = cdir
    C.WORKS_JSON = wf
    results = C.run_folder(jdir, D.derive, "B", None, write=True)

    lines = ["# Trial100 derivations (sheet B, settled codings)", "",
             f"{len(results)} works; written by `derive_all.py`.", "",
             "| phase | work | portrayal | science | units (portrayal) | errors | warnings |",
             "|---|---|---|---|---|---|---|"]
    order = sorted(results, key=lambda w: (works[w][0], titles[w].lower()))
    for w in order:
        r = results[w]
        d = r.get("derived")
        if d is None:
            lines.append(f"| {works[w][0]} | {titles[w]} | NOT DERIVED | | | {len(r['errors'])} | |")
            continue
        rated = rating_status(w)
        if rated:
            lines.append(f"| {works[w][0]} | {titles[w]} | {rated} | | | {len(r['errors'])} | |")
            continue
        units = "; ".join(f"{u['unit']}: {u['overall_portrayal']}" for u in d.get("by_unit", []))
        lines.append(f"| {works[w][0]} | {titles[w]} | {d['overall_portrayal']} | {d['science_valence']} "
                     f"| {units} | {len(r['errors'])} | {len(r['warnings'])} |")
    lines += ["", "## Errors", ""]
    for w in order:
        for e in results[w]["errors"]:
            lines.append(f"- {titles[w]} ({w}): {e.splitlines()[0]}")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    n_err = sum(bool(r["errors"]) for r in results.values())
    print(f"{len(results)} works derived into {jdir}; {n_err} with errors; summary in {OUT/'summary.md'}")


if __name__ == "__main__":
    main()
