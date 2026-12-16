"""Plan stage 2 of the codification study, restarted after stage 1b and again after the stopped run
(curator, 2026-12-11).

Every work coded so far (pilot, validation, stage 1b) was coded under earlier drafts, and each
round was used to revise the documents. Stage 2 therefore recodes all of them with the current
documents, frozen for the whole run, together with the new works:

- the 77 new works of `works.json` (the 10 of stage 1b included), the 20 pilot works
  (development) and the 22 validation works: 119 works, each coded once by an A agent;
- a new reliability subset: 10 works drawn at random from the new works not coded in stage 1b, not
  named in any coding document, and not cited in `stage2_stopped/open_issues.md` (the works whose
  codings informed the revisions), coded a second time by B agents;
- the stage 1b works are coded again once, so that their new codings can be compared with their
  stage 1b codings (no extra cost);
- tension analysts T1 and T2 on all 119 works, in batches, and one adjudicator per batch.

Works are sorted by year and dealt round-robin, so each batch spans the decades and the series
are spread. Writes `stage2/plan.json` and `stage2/plan.md`. Seeded, reproducible.

    uv run agents/codification/study/plan_stage2.py
"""
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
COD = ROOT / "agents" / "codification"
SEED = 20261213
N_RELIABILITY = 10
CODER_BATCH = 10      # works per A agent, about
TENSION_BATCH = 20    # works per analyst batch, about
# what the coders and analysts read: a work named there is not out of sample
DOCS = ["1_foundations.md", "2_facts.md", "3_judgements.md", "pilot/rulings.md", "pilot/format.md",
        "pilot/tension_sheet.md", "pilot/tension_format.md"]


def title_rec(i):
    return json.loads((ROOT / "data/titles" / f"{i}.json").read_text())


def label(i):
    t = title_rec(i)
    name = t["title"]["en"]
    ep = t.get("episode")
    if isinstance(ep, dict):
        name = f'{ep.get("series_title", "")} "{name}"'
    return name


def series(i):
    ep = title_rec(i).get("episode")
    return ep.get("series_imdb_id") if isinstance(ep, dict) else i


def named_in_docs(i):
    texts = [re.sub(r"\s+", " ", (COD / d).read_text()) for d in DOCS]
    keys = {v for v in title_rec(i)["title"].values() if isinstance(v, str) and len(v) > 4}
    return sorted({d for d, tx in zip(DOCS, texts) for k in keys
                   if re.search(r'[*"]' + re.escape(k) + r'[*",;:)]', tx)})


def deal(ids, n_batches):
    """Round-robin over the works sorted by year; then swap to keep one work per series a batch."""
    ids = sorted(ids, key=lambda i: (title_rec(i)["year"], i))
    batches = [[] for _ in range(n_batches)]
    for k, i in enumerate(ids):
        batches[k % n_batches].append(i)
    for b in batches:
        seen = {}
        for i in list(b):
            s = series(i)
            if s in seen:   # move it to a batch without that series
                for other in batches:
                    if other is not b and s not in {series(x) for x in other}:
                        b.remove(i)
                        other.append(i)
                        break
            else:
                seen[s] = i
    return [sorted(b, key=lambda i: (title_rec(i)["year"], i)) for b in batches]


def main():
    W = json.loads((HERE / "works.json").read_text())
    new = [x["imdb_id"] for x in W["new"]]
    stage1b = [x["imdb_id"] for x in W["new"] if x["double_coded"]]
    allw = new + W["development"] + W["validation"]
    origin = {**{i: "new" for i in new}, **{i: "stage1b" for i in stage1b},
              **{i: "development" for i in W["development"]}, **{i: "validation" for i in W["validation"]}}
    named = {i: named_in_docs(i) for i in allw}

    # works whose codings informed the revisions after the stopped run (cited in its open_issues.md)
    # are not out of sample (curator, 2026-12-11: the wider pool)
    cited_text = re.sub(r"\s+", " ", (HERE / "stage2_stopped" / "open_issues.md").read_text())
    short = {"tt0318913": ["TMNT"], "tt1318514": ["Rise"]}   # short names used in open_issues.md
    def cited(i):
        t = title_rec(i)
        keys = {v for v in t["title"].values() if isinstance(v, str) and len(v) > 2}
        ep = t.get("episode")
        if isinstance(ep, dict) and ep.get("series_title"):   # an episode cited by its series
            keys.add(re.sub(r"\s*\(\d{4}\)$", "", ep["series_title"]))
        keys.update(short.get(i, []))
        return any(re.search(r'[*"]' + re.escape(k) + r'[*",;:) ]', cited_text, re.I) for k in keys)
    pool = sorted(i for i in new if i not in stage1b and not named[i] and not cited(i))
    rng = random.Random(SEED)
    reliability = sorted(rng.sample(pool, N_RELIABILITY), key=lambda i: (title_rec(i)["year"], i))

    n_a = round(len(allw) / CODER_BATCH)
    coders = {f"A{k + 1}": b for k, b in enumerate(deal(allw, n_a))}
    half = (len(reliability) + 1) // 2
    coders["B1"], coders["B2"] = reliability[:half], reliability[half:]
    n_t = round(len(allw) / TENSION_BATCH)
    tbatches = deal(allw, n_t)
    tension = {f"b{k + 1}": {"analysts": [f"T1-b{k + 1}", f"T2-b{k + 1}"], "adjudicator": f"J-b{k + 1}",
                             "works": b} for k, b in enumerate(tbatches)}

    plan = {"seed": SEED, "works": len(allw), "frozen_documents": {
                "2_facts.md": "draft 11", "3_judgements.md": "draft 8", "6_tensions.md": "draft 11",
                "pilot/tension_sheet.md": "revised after stages 1 and 1b"},
            "reliability": reliability, "stage1b_recoded": stage1b,
            "named_in_documents": {i: d for i, d in named.items() if d},
            "origin": origin, "coders": coders, "tension_batches": tension}
    out = HERE / "stage2"
    out.mkdir(exist_ok=True)
    (out / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False))

    L = ["# Stage 2 plan (restart after stage 1b)", "",
         f"Made by `plan_stage2.py` (seed {SEED}). {len(allw)} works: {len(new)} new "
         f"({len(stage1b)} of them coded in stage 1b), {len(W['development'])} pilot (development), "
         f"{len(W['validation'])} validation. Each is coded once by an A agent; the {len(reliability)} "
         "reliability works are coded again by B1 and B2. All are analysed by T1 and T2 in batches, "
         "and each batch is adjudicated.", "",
         "Origin marks: **R** reliability (new, unused, not named in any document) · **1b** coded in "
         "stage 1b · **dev** pilot work · **val** validation work · **ex** named as an example in a "
         "document the agents read (not out of sample).", ""]

    def mark(i):
        m = {"new": "", "stage1b": "1b", "development": "dev", "validation": "val"}[origin[i]]
        m = ", ".join(x for x in (m, "R" if i in reliability else "", "ex" if named[i] else "") if x)
        return m

    def table(ids):
        rows = ["| IMDb | Work | Year | Type | Dossier KB | Marks |", "|---|---|---|---|---|---|"]
        for i in ids:
            t = title_rec(i)
            kb = round((ROOT / "data/dossiers" / f"{i}.md").stat().st_size / 1024, 1)
            rows.append(f"| {i} | {label(i)} | {t['year']} | {t['type']} | {kb} | {mark(i)} |")
        return rows

    L += ["## Reliability subset (coded by an A agent and by B1 or B2)", ""] + table(reliability) + [""]
    L += ["## Coders", ""]
    for ag, ids in coders.items():
        L += [f"### {ag} ({len(ids)} works)", ""] + table(ids) + [""]
    L += ["## Tension batches (two analysts each, then one adjudicator)", ""]
    for b, d in tension.items():
        L += [f"### {b}: {', '.join(d['analysts'])}; {d['adjudicator']} ({len(d['works'])} works)", "",
              " ".join(d["works"]), ""]
    (out / "plan.md").write_text("\n".join(L) + "\n")
    print(f"{len(allw)} works; {len(coders)} coders; {len(tension)} tension batches; "
          f"reliability pool {len(pool)}; named in documents {sum(1 for d in named.values() if d)}")


if __name__ == "__main__":
    main()
