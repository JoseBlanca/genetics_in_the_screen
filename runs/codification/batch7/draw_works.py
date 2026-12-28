"""Draw the 100 works of batch 7 (the curator, 2026-12-27), the first genetics batch coded with the shared rules.

The design of batches 2 to 6 (runs/codification/batch6/draw_works.py): entries with a dossier, not
documentaries, in scope (genetics as a plot theme, or eugenics or nature_nurture); systematic PPS within a
decade bin, eugenics and nature-nurture works drawn GROUP_BOOST times as often; one work per series; 20 works
double-coded.

Changes from batch 6's draw:
- no work before 1990 is left, so the two later bins share the 100 in proportion to the works left in each;
- excluded too: the works of batch 6, the works the curator reserved on 2026-12-24 (coordination.md), the works
  named in the shared sheets and prompts, and any work of a series one of the coded or reserved ones belongs to;
- a work already coded with the shared rules (medical works, naturalists) can be drawn: its coding stands.

    uv run runs/codification/batch7/draw_works.py      # writes works.json, works.md
"""

from __future__ import annotations

import json
import random
import re
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
COMMIT = "051d6919d"
SEED = 20261228
N_TOTAL = 100
N_DOUBLE = 20
GROUP_BOOST = 3.0
# decade bin -> works to draw: in proportion to the 215 and 375 left, one per series
ALLOC = {"1990-2009": 36, "2010 on": 64}
NAMING_DOCS = [*sorted((ROOT / "docs/agent_docs/sheets").rglob("*.md")), *sorted((ROOT / "docs/theory").glob("*.md")),
               *sorted((ROOT / "runs/shared/sheets").rglob("*.md")), *sorted((ROOT / "runs/shared/prompts").glob("*.md")),
               ROOT / "docs/rulings.md", ROOT / "docs/dossier_tasks.md"]
TRIAL_WORKS = ROOT / "runs/codification/trials/judgements/works.json"
TRIAL100 = ROOT / "runs/archive/codification_trial100/works.json"
BATCH2 = ROOT / "runs/codification/batch2/works.json"
BATCH3 = ROOT / "runs/codification/batch3/works.json"
BATCH4 = ROOT / "runs/codification/batch4/works.json"
BATCH5 = ROOT / "runs/codification/batch5/works.json"
BATCH6 = ROOT / "runs/codification/batch6/works.json"
COORDINATION = ROOT / "runs/codification/coordination.md"
SHARED_CODINGS = ROOT / "runs/shared/codings"
N_RESERVED = 34


def git_show(path: str) -> str:
    return subprocess.run(["git", "show", f"{COMMIT}:{path}"], cwd=ROOT, capture_output=True, text=True,
                          check=True, timeout=60).stdout


def git_files(folder: str) -> list[str]:
    out = subprocess.run(["git", "ls-tree", "--name-only", COMMIT, f"{folder}/"], cwd=ROOT, capture_output=True,
                         text=True, check=True, timeout=60).stdout
    return sorted(out.split())


def decade_bin(year: int) -> str:
    if year < 1960:
        return "before 1960"
    if year < 1990:
        return "1960-1989"
    if year < 2010:
        return "1990-2009"
    return "2010 on"


def groups(d) -> tuple:
    s = d.get("scope") or {}
    g = set(s.get("groups") or [])
    out = []
    if "genetics" in g and s.get("prominence") == "plot_theme":
        out.append("genetics")
    out += [x for x in ("eugenics", "nature_nurture") if x in g]
    return tuple(out)


def portrayal(d) -> str:
    v = (d.get("evaluation") or {}).get("overall_portrayal", "not_evaluated")
    return v.get("value", "not_evaluated") if isinstance(v, dict) else str(v)


def series_of(d) -> str:
    ep = d.get("episode")
    if d["type"] == "episode" and isinstance(ep, dict):
        return ep.get("series_imdb_id") or d["imdb_id"]
    return d["imdb_id"]


def label(d) -> str:
    t = d["title"].get("en") or d["title"].get("original")
    ep = d.get("episode")
    if isinstance(ep, dict) and ep.get("series_title"):
        return f'{ep["series_title"]} "{t}"'
    return t


def size(d) -> float:
    return GROUP_BOOST if set(groups(d)) & {"eugenics", "nature_nurture"} else 1.0


def named_works(recs) -> dict[str, str]:
    """{imdb_id: the document naming it}: by id anywhere, by title in *italics* or "quotes"."""
    texts = {str(p.relative_to(ROOT)): re.sub(r"\s+", " ", git_show(str(p.relative_to(ROOT)))) for p in NAMING_DOCS
             if str(p.relative_to(ROOT)) in git_files(str(p.parent.relative_to(ROOT)))}
    out = {}
    for d in recs:
        i = d["imdb_id"]
        keys = {v for v in (d["title"].get("en"), d["title"].get("original")) if isinstance(v, str) and len(v) > 4}
        for doc, tx in texts.items():
            if i in tx or any(re.search(r'[*"“]' + re.escape(k) + r'[*"”,;:.)]', tx) for k in keys):
                out[i] = doc
                break
    return out


def pps_systematic(units: list, n: int, rng: random.Random) -> tuple[list, dict]:
    """Systematic PPS: n draws over the cumulated size measure. A unit larger than the step is
    taken with certainty and the rest redrawn. Returns (chosen, inclusion probability by id)."""
    units = list(units)
    certain, probs = [], {}
    while True:
        total = sum(size(d) for d in units)
        k = n - len(certain)
        if k <= 0 or not units:
            break
        big = [d for d in units if size(d) * k >= total]
        if not big:
            break
        for d in big:
            certain.append(d)
            probs[d["imdb_id"]] = 1.0
            units.remove(d)
    k = n - len(certain)
    chosen = list(certain)
    if k > 0 and units:
        total = sum(size(d) for d in units)
        step = total / k
        start = rng.uniform(0, step)
        points = [start + j * step for j in range(k)]
        cum, j = 0.0, 0
        for d in units:
            lo, cum = cum, cum + size(d)
            probs[d["imdb_id"]] = min(1.0, size(d) * k / total)
            while j < len(points) and lo <= points[j] < cum:
                if d not in chosen:
                    chosen.append(d)
                j += 1
    return chosen, probs


def sort_key(d):
    return (groups(d), d["type"], portrayal(d), d["year"], d["imdb_id"])


def main():
    recs = [json.loads(git_show(f)) for f in git_files("works/entries") if f.endswith(".json")]
    dossiers = set(git_files("works/dossiers"))
    by_id = {d["imdb_id"]: d for d in recs}
    trial = set(json.loads(TRIAL_WORKS.read_text())["works"])
    trial100 = {w["imdb_id"] for w in json.loads(TRIAL100.read_text())["works"]}
    batch2 = {w["imdb_id"] for w in json.loads(BATCH2.read_text())["works"]}
    batch3 = {w["imdb_id"] for w in json.loads(BATCH3.read_text())["works"]}
    batch4 = {w["imdb_id"] for w in json.loads(BATCH4.read_text())["works"]}
    batch5 = {w["imdb_id"] for w in json.loads(BATCH5.read_text())["works"]}
    batch6 = {w["imdb_id"] for w in json.loads(BATCH6.read_text())["works"]}
    note = COORDINATION.read_text()
    reserved = set(re.findall(r"tt\d+", note[note.index("- **Reserved"):note.index("- Finish the works already")]))
    if len(reserved) != N_RESERVED:
        raise SystemExit(f"{len(reserved)} reserved works in {COORDINATION}, expected {N_RESERVED}")
    held = []
    named = named_works(recs)
    excluded = {}
    pop = []
    for d in recs:
        i = d["imdb_id"]
        if d.get("documentary") != "no" or not groups(d) or f"works/dossiers/{i}.md" not in dossiers:
            continue
        if i in trial100:
            excluded[i] = "drawn for the trial"
        elif i in batch2:
            excluded[i] = "drawn for batch 2"
        elif i in batch3:
            excluded[i] = "drawn for batch 3"
        elif i in batch4:
            excluded[i] = "drawn for batch 4"
        elif i in batch5:
            excluded[i] = "drawn for batch 5"
        elif i in batch6:
            excluded[i] = "drawn for batch 6"
        elif i in reserved:
            excluded[i] = "reserved"
        elif i in trial:
            excluded[i] = "trial work"
        elif i in named:
            excluded[i] = f"named in {named[i]}"
        else:
            pop.append(d)
    used_series = {series_of(by_id[i]) for i in trial100 | batch2 | batch3 | batch4 | batch5 | batch6 | reserved | trial if i in by_id}
    for d in pop:
        if series_of(d) in used_series:
            excluded[d["imdb_id"]] = "series already coded"
    pop = [d for d in pop if d["imdb_id"] not in excluded]
    rng = random.Random(SEED)
    chosen, probs = [], {}
    carry = 0
    for b, n in ALLOC.items():
        n += carry
        stratum = sorted((d for d in pop if decade_bin(d["year"]) == b), key=sort_key)
        # one work per series: shuffle within series, keep the first
        by_series = {}
        for d in rng.sample(stratum, len(stratum)):
            by_series.setdefault(series_of(d), d)
        stratum = sorted(by_series.values(), key=sort_key)
        got, p = pps_systematic(stratum, min(n, len(stratum)), rng)
        chosen += got
        probs.update({d["imdb_id"]: p[d["imdb_id"]] for d in got})
        carry = n - len(got)
    if len(chosen) != N_TOTAL - len(held):
        raise SystemExit(f"drew {len(chosen)} works, expected {N_TOTAL - len(held)}")

    # double-coded: systematic sampling over the sorted draw (never the held-out works)
    rest = sorted(chosen, key=lambda d: (decade_bin(d["year"]), *sort_key(d)))
    step = len(rest) / N_DOUBLE
    start = rng.uniform(0, step)
    double = {rest[int(start + j * step)]["imdb_id"] for j in range(N_DOUBLE)}

    rows = []
    for d in sorted([by_id[i] for i in held] + chosen, key=lambda d: (d["year"], d["imdb_id"])):
        i = d["imdb_id"]
        rows.append({
            "imdb_id": i, "title": label(d), "year": d["year"], "type": d["type"],
            "decade_bin": decade_bin(d["year"]), "groups": list(groups(d)),
            "prominence": (d.get("scope") or {}).get("prominence"), "portrayal": portrayal(d),
            "dossier_kb": round(len(git_show(f"works/dossiers/{i}.md").encode()) / 1024, 1),
            "double_coded": i in double,
            "coded_already": (SHARED_CODINGS / i).is_dir(),
            "inclusion_probability": round(probs[i], 4),
        })
    out = {"commit": COMMIT, "seed": SEED, "group_boost": GROUP_BOOST, "allocation": ALLOC, "population": len(pop),
           "excluded": excluded, "works": rows}
    (HERE / "works.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")

    pop_all = pop
    reasons = Counter(v if v.startswith(("drawn", "trial", "series", "reserved")) else "named in a document" for v in excluded.values())
    lines = ["# Batch 7: the works (drawn 2026-12-27 at the curator's request; list not yet reviewed by the curator)", "",
             f"Drawn by `draw_works.py` (seed {SEED}) from the entries committed at {COMMIT}. Population: {len(pop)} works "
             f"after excluding {len(excluded)} (" + ", ".join(f"{k} {v}" for k, v in sorted(reasons.items())) + ")."
             f" Eugenics and nature-nurture works are drawn {GROUP_BOOST:g} times as "
             "often as genetics-only works; one work per series. "
             "`p` is each work's probability of being drawn from this population, which leaves out the works of the earlier batches.", "",
             "| # | IMDb | Work | Year | Type | Groups | Site portrayal | Dossier KB | p | Double-coded |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for n, r in enumerate(rows, 1):
        lines.append(f"| {n} | {r['imdb_id']} | {r['title']} | {r['year']} | {r['type']} | "
                     f"{', '.join(r['groups'])} | {r['portrayal']} | {r['dossier_kb']} | {r['inclusion_probability']:.4f} | "
                     f"{'yes' if r['double_coded'] else ''} |")
    lines += ["", "## Mix: sample (population)", ""]
    for key, f in (("decade_bin", lambda d: decade_bin(d["year"])), ("type", lambda d: d["type"]),
                   ("groups", lambda d: "+".join(groups(d))), ("portrayal", portrayal)):
        s = Counter(r[key] if key != "groups" else "+".join(r["groups"]) for r in rows)
        p = Counter(f(d) for d in pop_all)
        lines.append(f"- {key}: " + ", ".join(f"{k} {s.get(k, 0)} ({p[k]})" for k in sorted(p)))
    dbl = [r for r in rows if r["double_coded"]]
    lines += ["", f"Double-coded ({len(dbl)}): " + "; ".join(f"{r['title']} ({r['year']})" for r in dbl)]
    lines += ["", f"Dossiers under 3 KB (thin; the enrichment stage should look first): "
              + ", ".join(f"{r['title']} ({r['dossier_kb']})" for r in rows if r["dossier_kb"] < 3)]
    (HERE / "works.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-12:]))


if __name__ == "__main__":
    main()
