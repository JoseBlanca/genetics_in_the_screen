"""Draw the sample of R013 (protocol.md, sections 1 and 2) and write the reading packets. Reads candidates_all.csv, the reports whose verdicts were seen, and the key of the
curator's unfinished blind checks, only to leave those works out; it never prints or writes which they are. Writes sample.csv, pairs.csv and packets/.
Run: uv run runs/explore/creator_creature_sympathy/draw.py"""
import json
import random
import re
import shutil
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
SEED, PER_CELL, MAX_PAIRS = 20261231, 2, 3
SEEN = {"tt0020549", "tt0050723", "tt1021759", "tt0359013", "tt0827559", "tt0100904"}  # verdicts seen during the audit
REPORTS = ("chain.md", "main_results.md", "position_harm_and_mind.md")
DROP_SECTIONS = ("Framing and tone",)
DROP_LINES = re.compile(r"How the work presents them|Message about|<!--|\b(hero|villain|antagonist|protagonist)\b.*\bframing\b", re.I)


def withheld():
    key = json.loads((ROOT / "runs/beings/human_validation/private_do_not_open/key.json").read_text(encoding="utf-8"))
    other = json.loads((ROOT / "runs/portrayals/private/human_key.json").read_text(encoding="utf-8"))
    return {c["imdb_id"] for c in key["cases"]} | set(re.findall(r"tt\d+", json.dumps(other)))


def named(titles):
    text = "\n".join((ROOT / "runs/beings/results" / r).read_text(encoding="utf-8") for r in REPORTS)
    return {i for i, t in titles.items() if re.search(rf"\*{re.escape(t.split(':')[0])}", text) or f"*{t}*" in text}


def clean(text):
    kept, skip = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            skip = line[3:].strip().startswith(DROP_SECTIONS)
        if not skip and not DROP_LINES.search(line):
            kept.append(line)
    return "\n".join(kept)


def main():
    t = pd.read_csv(OUT / "candidates_all.csv", dtype=str, keep_default_na=False)
    t = t[(t.match == "matched") & (t.role == "makes or changes it") & (t.same_unit == "True")]
    frame = t[~t.imdb_id.isin(SEEN | named(dict(zip(t.imdb_id, t.title, strict=True))) | withheld())]
    rng = random.Random(SEED)
    order, cells = {}, {}
    for i, g in frame.groupby("imdb_id"):
        pairs = sorted(g[["unit", "scientist", "being"]].itertuples(index=False, name=None))
        rng.shuffle(pairs)
        order[i] = pairs
        first = g[(g.unit == pairs[0][0]) & (g.scientist == pairs[0][1]) & (g.being == pairs[0][2])].iloc[0]
        cells.setdefault((first.type, "human" if first.subject == "human" else "not wholly human", first["mode"]), []).append(i)
    print("works in the frame:", t.imdb_id.nunique(), "; can be drawn:", len(order))
    print({" / ".join(k): len(v) for k, v in sorted(cells.items())})
    drawn = [(i, k) for k, v in sorted(cells.items()) for i in rng.sample(v, min(PER_CELL, len(v)))]
    rng.shuffle(drawn)
    shutil.rmtree(OUT / "packets", ignore_errors=True)
    (OUT / "packets").mkdir()
    sample, pairs = [], []
    for n, (i, cell) in enumerate(drawn, 1):
        g = frame[frame.imdb_id == i]
        sample.append({"n": n, "imdb_id": i, "title": g.title.iloc[0], "year": g.year.iloc[0], "type": cell[0], "being": cell[1], "mode": cell[2], "pairs_in_frame": len(order[i])})
        lines = [f"# {n}. {g.title.iloc[0]} ({g.year.iloc[0]}, {cell[0]}) {i}", "", "Pairs to examine, in this order:"]
        for m, (u, s, b) in enumerate(order[i][:MAX_PAIRS], 1):
            row = g[(g.unit == u) & (g.scientist == s) & (g.being == b)].iloc[0]
            pairs.append({"n": n, "imdb_id": i, "pair": m, "unit": u, "scientist": s, "scientist_name": row.scientist_name, "being": b, "being_name": row.being_name})
            lines.append(f"{m}. {row.scientist_name} / {row.being_name}" + ("" if u == "not_applicable" else f" (storyline: {u})"))
        for suffix in ("", ".enrichment"):
            path = ROOT / f"works/dossiers/{i}{suffix}.md"
            lines += ["", f"=== {path.name}", clean(path.read_text(encoding="utf-8"))]
        (OUT / f"packets/{n:02d}_{i}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    pd.DataFrame(sample).to_csv(OUT / "sample.csv", index=False, lineterminator="\n")
    pd.DataFrame(pairs).to_csv(OUT / "pairs.csv", index=False, lineterminator="\n")
    print(pd.DataFrame(sample).to_string())
    print(pd.DataFrame(pairs).to_string())


if __name__ == "__main__":
    main()
