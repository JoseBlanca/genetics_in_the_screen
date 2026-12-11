"""Draw the stratified sample of new works for the 100-work study.

Population: titles with a dossier, not documentaries, in scope (at least one scope group).
Excluded: the pilot works, the validation works, every work named in the coding documents
(ids, or titles in italics: they are examples the coders read), and every work the earlier rounds coded
(round2/, prototype_test/, proposal_*; scratch folders ignored). At most one work per series (an episode is skipped
when its series, or another episode of it, is already drawn).

Strata: decade bins, with early decades over-sampled (ALLOC); within a bin, draws follow the
bin's mix of type (film, episode, series) and prominence (plot_theme, mention), by
largest remainder. The draw is seeded, so it is reproducible.

    uv run agents/codification/study/select_works.py            # writes works.json, works.md
"""

import glob
import json
import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
COD = ROOT / "agents" / "codification"
HERE = Path(__file__).resolve().parent
SEED = 20261211
N_NEW = 77  # 23 validation works + 77 = 100
N_RELIABILITY = 10  # new works also double-coded

PILOT = """tt0017621 tt0220107 tt0076210 tt0083658 tt0093815 tt0708806 tt0751116 tt0110216
tt0114508 tt0117108 tt0130423 tt0190641 tt0345061 tt0335121 tt1244659 tt1216520 tt1598778
tt1756750 tt2798920 tt2758950""".split()

# The validation set (1_foundations.md), as resolved on 2026-12-11. Conviction (tt1244754) and
# CSI (tt0247082) are forensics-only, hence out of scope since the curator's ruling of
# 2026-12-11; "Fragile Balance" is now part of the Stargate SG-1 series entry (tt0118480),
# which also takes CSI's place as the anthology test. See HANDOFF.md.
VALIDATION = """tt0399201 tt0077269 tt0119177 tt0104756 tt0289043 tt1017460 tt0096320 tt8589698
tt3967856 tt1078588 tt0091064 tt0007558 tt2234222 tt1334260 tt0275847 tt1318514 tt2331143
tt3316960 tt0160056 tt0708767 tt0751137 tt0118480""".split()
DROPPED_VALIDATION = ["tt1244754", "tt0247082"]

# decade bin -> number of works to draw
ALLOC = {"before 1960": 12, "1960-1989": 15, "1990-2009": 25, "2010 on": 25}


def decade_bin(year: int) -> str:
    if year < 1960:
        return "before 1960"
    if year < 1990:
        return "1960-1989"
    if year < 2010:
        return "1990-2009"
    return "2010 on"


def ids_in(paths) -> set[str]:
    found = set()
    for p in paths:
        p = Path(p)
        files = [p] if p.is_file() else [f for f in p.rglob("*") if f.is_file() and "scratch" not in f.parts]
        for f in files:
            found.update(re.findall(r"tt\d{7,8}", f.name))
            if f.suffix in {".md", ".json", ".txt"}:
                found.update(re.findall(r"tt\d{7,8}", f.read_text(errors="ignore")))
    return found


def named_in(docs, recs) -> set[str]:
    """Works the coding documents name as examples, in italics (*Title*)."""
    text = "\n".join(Path(d).read_text() for d in docs)
    named = set(re.findall(r"\*([^*\n]{3,80})\*", text))
    return {d["imdb_id"] for d in recs if d["title"]["en"] in named or d["title"]["original"] in named}


def portrayal(d) -> str:
    v = d["evaluation"]["overall_portrayal"]
    return v["value"] if isinstance(v, dict) else v


def series_of(d) -> str:
    if d["type"] == "series":
        return d["imdb_id"]
    if isinstance(d["episode"], dict):
        return d["episode"].get("series_imdb_id", d["imdb_id"])
    return d["imdb_id"]


def largest_remainder(counts: Counter, n: int) -> dict:
    total = sum(counts.values())
    quotas = {k: n * c / total for k, c in counts.items()}
    alloc = {k: int(q) for k, q in quotas.items()}
    for k in sorted(quotas, key=lambda k: quotas[k] - alloc[k], reverse=True)[: n - sum(alloc.values())]:
        alloc[k] += 1
    return alloc


def main():
    docs = [COD / f for f in ("1_foundations.md", "2_facts.md", "3_judgements.md",
                               "4_analysis.md", "5_prototypes.md", "6_tensions.md")]
    earlier = [COD / "round2", COD / "prototype_test", *COD.glob("proposal_*")]
    recs = [json.loads(Path(f).read_text()) for f in sorted(glob.glob(str(ROOT / "data/titles/*.json")))]
    excluded = (set(PILOT) | set(VALIDATION) | set(DROPPED_VALIDATION) | ids_in(docs) | ids_in(earlier)
                | named_in(docs, recs))
    pop = [d for d in recs
           if (ROOT / "data/dossiers" / f"{d['imdb_id']}.md").exists()
           and d["documentary"] == "no"
           and d["scope"]["groups"]
           and d["imdb_id"] not in excluded]
    # series already used by excluded works (e.g. Star Trek TNG, The X-Files episodes in the pilot)
    used_series = {series_of(d) for d in recs if d["imdb_id"] in excluded}

    rng = random.Random(SEED)
    chosen = []
    carry = 0  # a bin with too few works passes its deficit to the next bin
    for b, n in ALLOC.items():
        n += carry
        stratum = [d for d in pop if decade_bin(d["year"]) == b]
        cells = Counter((d["type"], d["scope"]["prominence"]) for d in stratum)
        for cell, k in sorted(largest_remainder(cells, n).items()):
            cand = [d for d in stratum if (d["type"], d["scope"]["prominence"]) == cell]
            rng.shuffle(cand)
            taken = 0
            for d in cand:
                if taken == k:
                    break
                s = series_of(d)
                if s in used_series:
                    continue
                used_series.add(s)
                chosen.append(d)
                taken += 1
        # a cell short of works (one work per series) is made up from the rest of the bin
        rest = [d for d in stratum if d not in chosen and series_of(d) not in used_series]
        rng.shuffle(rest)
        while sum(decade_bin(d["year"]) == b for d in chosen) < n and rest:
            d = rest.pop()
            if series_of(d) in used_series:
                continue
            used_series.add(series_of(d))
            chosen.append(d)
        carry = n - sum(decade_bin(d["year"]) == b for d in chosen)

    order = list(range(len(chosen)))
    rng.shuffle(order)
    reliability = {chosen[i]["imdb_id"] for i in order[:N_RELIABILITY]}

    rows = []
    for d in sorted(chosen, key=lambda d: (d["year"], d["imdb_id"])):
        ep = d["episode"]
        title = d["title"]["en"]
        if isinstance(ep, dict):
            title = f'{ep.get("series_title", "")} "{title}"'
        size = (ROOT / "data/dossiers" / f"{d['imdb_id']}.md").stat().st_size
        rows.append({
            "imdb_id": d["imdb_id"], "title": title, "year": d["year"], "type": d["type"],
            "decade_bin": decade_bin(d["year"]), "prominence": d["scope"]["prominence"],
            "groups": d["scope"]["groups"], "portrayal": portrayal(d),
            "dossier_kb": round(size / 1024, 1), "double_coded": d["imdb_id"] in reliability,
        })

    out = {"seed": SEED, "population": len(pop), "validation": VALIDATION,
           "dropped_validation": DROPPED_VALIDATION, "development": PILOT, "new": rows}
    (HERE / "works.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")

    lines = [f"# The new works ({len(rows)}), drawn by `select_works.py` (seed {SEED})", "",
             f"Population after exclusions: {len(pop)} works. Proposed for the curator's review: "
             "replace any work by asking for a redraw or naming another.", "",
             "| # | IMDb | Work | Year | Type | Prominence | Groups | Site portrayal | Dossier KB | Double-coded |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        lines.append(f"| {i} | {r['imdb_id']} | {r['title']} | {r['year']} | {r['type']} | {r['prominence']} | "
                     f"{', '.join(r['groups'])} | {r['portrayal']} | {r['dossier_kb']} | {'yes' if r['double_coded'] else ''} |")
    lines += ["", "## Mix", ""]
    for key in ("decade_bin", "type", "prominence", "portrayal"):
        lines.append(f"- {key}: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(r[key] for r in rows).items())))
    lines.append("- groups: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(g for r in rows for g in r["groups"]).items())))
    (HERE / "works.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-6:]))


if __name__ == "__main__":
    main()
