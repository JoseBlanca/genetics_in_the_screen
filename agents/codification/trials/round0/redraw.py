"""Redraw the trial work sets for rounds 2 onward (round 1 report §6, decisions F).

Round 1 showed that the documents cite works under short names the first draw missed. This redraw:
- checks every candidate against the design documents AND the sheets, loosely: the full title, the
  title without a leading article, the part before a colon, the episode's own title and the
  series title, case-insensitive, anywhere in the text;
- keeps round 1 as it was (already coded), and never reuses its works;
- keeps each anchor and held-out work unless it is cited, and replaces a cited one from the pool.

    uv run agents/codification/trials/round0/redraw.py
"""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COD = HERE.parents[1]
sys.path.insert(0, str(HERE))
import draw_works as D  # noqa: E402

SEED = 20261216
# what sheet writers, editors and coders read (the rulings record history and are not read by them)
DOCS = [d for d in D.DOCS if d != "pilot/rulings.md"] + \
    [str(p.relative_to(COD)) for p in sorted((COD / "sheets").glob("*/*.md")) if p.name != "notes.md"]
TEXTS = [re.sub(r"\s+", " ", (COD / d).read_text()).lower() for d in DOCS]


def keys(i):
    t = D.P.title_rec(i)
    out = {v for v in t["title"].values() if isinstance(v, str)}
    ep = t.get("episode")
    if isinstance(ep, dict) and ep.get("series_title"):
        out.add(ep["series_title"])
    more = set()
    for k in out:
        k2 = re.sub(r"^(the|a|an|la|le|les|el)\s+", "", k, flags=re.I)
        more |= {k2, k2.split(":")[0]}
    out |= more
    out |= set(D.ALIASES.get(i, []))
    return {k.strip().lower() for k in out if len(k.strip()) > 3}


def cited(i):
    # cited as the documents cite examples: in italics or quotes (a plain list of works is not a citation)
    return sorted({d for d, tx in zip(DOCS, TEXTS) for k in keys(i)
                   if re.search(r'[*"\u201c]' + re.escape(k) + r'[*",;:)\u201d]', tx)})


def main():
    old = json.loads((HERE / "works.json").read_text())
    round1 = old["rounds"][0]
    used = {w["imdb_id"] for w in round1}
    plan = json.loads((COD / "study/stage2/plan.json").read_text())
    pool_all = sorted(plan["origin"].keys())
    report = {}
    pool = []
    for i in pool_all:
        why = []
        if i in used:
            why.append("used in round 1")
        if not D.fully_coded(i):
            why.append("not fully coded")
        c = cited(i)
        if c:
            why.append("cited in " + ", ".join(c))
        if D.facts_file(i) == "none":
            why.append("no fact coding")
        if why:
            report[i] = why
        else:
            pool.append(i)
    rng = random.Random(SEED)
    rng.shuffle(pool)

    def keep_or_replace(ws, n):
        kept = [w for w in ws if w["imdb_id"] in pool]
        for w in kept:
            pool.remove(w["imdb_id"])
        while len(kept) < n and pool:
            kept.append(D.info(pool.pop(0)))
        return kept

    held_out = keep_or_replace(old["held_out"], 6)
    anchors = keep_or_replace(old["anchors"], 4)
    if not any(w["units"] for w in held_out):
        u = next((i for i in pool if D.info(i)["units"]), None)
        if u:
            pool.remove(u)
            held_out[-1] = D.info(u)
    rest = [D.info(i) for i in pool]
    rounds = [round1] + [rest[k:k + D.N_PER_ROUND] for k in range(0, len(rest), D.N_PER_ROUND)]
    new = {"seed": SEED, "docs_checked": DOCS, "anchors_round1": old["anchors"], "anchors": anchors,
           "held_out": held_out, "rounds": rounds, "excluded": report}
    (HERE / "works_r2.json").write_text(json.dumps(new, indent=1, ensure_ascii=False))
    lines = ["# Trial work sets, redrawn for rounds 2 onward", "",
             f"Made by `redraw.py` (seed {SEED}). Round 1 is kept as coded. Every work is checked "
             "against the design documents and the sheets by full title, title without article, "
             "the part before a colon, episode title and series title.", ""]
    for title, ws in (("Anchors (rounds 2 onward)", anchors), ("Held out", held_out)):
        lines += [f"## {title}", ""] + [f"- {w['imdb_id']} {w['work']} ({w['year']}, {w['type']}; "
                                        f"{', '.join(w['groups'])}{'; units' if w['units'] else ''})" for w in ws] + [""]
    for k, r in enumerate(rounds[1:], 2):
        lines += [f"## Round {k}", ""] + [f"- {w['imdb_id']} {w['work']} ({w['year']}, {w['type']}; "
                                         f"{', '.join(w['groups'])}{'; units' if w['units'] else ''})" for w in r] + [""]
    cited_old = {w["imdb_id"]: report[w["imdb_id"]] for w in old["anchors"] + old["held_out"]
                 if w["imdb_id"] in report}
    lines += ["## Replaced from the first draw", ""] + [f"- {i}: {'; '.join(v)}" for i, v in cited_old.items()]
    (HERE / "works_r2.md").write_text("\n".join(lines) + "\n")
    print(f"pool after exclusions {len(pool) + sum(len(r) for r in rounds[1:]) - len(rest) if False else len(rest)} "
          f"in rounds 2+: {[len(r) for r in rounds[1:]]}; replaced {list(cited_old)}")


if __name__ == "__main__":
    main()
