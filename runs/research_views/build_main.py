"""Draws the 100 works of the main round, makes packets, batches and prompts (private/main/plan.md). Launches nothing and gives readers no value of any coding.
Run: uv run runs/research_views/build_main.py"""
import csv
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = HERE / "main"
TOP = "runs/research_views"
SEED = 20261251
N_DRAWN = 95
N_NOW = 80  # the other 15 are a reserve: 100 works would pass the cost Jose approved
CERTAIN = ("tt0386741", "tt1920846", "tt0063442", "tt2903538", "tt8908432")
TRY_CERTAIN = CERTAIN[:3]
VERBS = {"create": "making", "modify": "altering", "use": "using or trying something on", "discover": "finding out about, or testing", "care": "treating", "raise": "raising"}
SHEETS = (("c1", "sheet_main_1.md"), ("c2", "sheet_main_2.md"))


def get_field(r):
    return "mind" if r["field"].startswith("psych") else r["field"]


def get_cell(r):
    """Field and portrayal. The one neutral medical work was in R002, so none is left to draw: joined to the neutral genetic ones."""
    c = (get_field(r), r["portrayal"])
    return ("genetic", "neutral") if c == ("medical", "neutral") else c


def read_frame():
    """One row per work with a research act; genetics first where a work is listed twice."""
    frame = {}
    for r in sorted(build.rows("runs/explore/why_research_negative/cases.csv"), key=lambda r: r["field"] != "genetic"):
        if r["no_act"] == "no":
            frame.setdefault(r["imdb_id"], r)
    return frame


def allocate(cells, pools, n):
    """In proportion to the frame, at least one where any is left, never more than is left; largest remainders."""
    total = sum(cells[c] for c in cells if pools[c])
    exact = {c: n * cells[c] / total for c in cells if pools[c]}
    out = {c: min(max(1, int(x)), len(pools[c])) for c, x in exact.items()}
    for c in sorted(exact, key=lambda c: (-(exact[c] - int(exact[c])), c)):
        if sum(out.values()) < n and out[c] < len(pools[c]) and out[c] < exact[c]:
            out[c] += 1
    assert sum(out.values()) == n, out
    return out


def draw(frame):
    held = {r["imdb_id"] for f in ("sample.csv", "sample_psych.csv") for r in build.rows(f"runs/portrayals/private/{f}")}
    seen = {r["imdb_id"] for r in build.rows(f"{TOP}/private/works.csv")}
    assert set(CERTAIN) <= set(frame) and not set(CERTAIN) & held
    cells, pools = Counter(), defaultdict(list)
    for i, r in sorted(frame.items()):
        if i not in CERTAIN:
            c = get_cell(r)
            cells[c] += 1
            if i not in held | seen:
                pools[c].append(i)
    chance = random.Random(SEED)
    now, later = allocate(cells, pools, N_NOW), []
    drawn = []
    for c, n in sorted(allocate(cells, pools, N_DRAWN).items()):
        assert n >= now[c], c
        picked = chance.sample(pools[c], n)
        drawn += picked[: now[c]]
        later += picked[now[c] :]
    assert len(drawn) == N_NOW
    return drawn, later, cells, pools, chance


def name_research(r):
    """Who does what to whom, from the settled acts; no outcome, motive, agreement or judgement."""
    base = "works/codings" if r["field"] == "genetic" else "runs/shared/codings"
    d = json.loads((ROOT / base / r["imdb_id"] / "facts.json").read_text(encoding="utf-8"))
    names = {p["id"]: p["name"] for p in d["participants"]}
    acts = [a for a in d["actions"] if str(a["order"]) in r["research_acts"].split("|")]
    assert acts, r["imdb_id"]
    lines = []
    for a in [a for a in acts if a["act"] in VERBS] or acts:
        who = "; ".join(names.get(x, "somebody not named") for x in a["agents"])
        products = [p for p in a["patients"] if p["role"] == "product"]
        patients = products if a["act"] == "create" and products else a["patients"]
        whom = "; ".join(dict.fromkeys(names.get(p["id"], "somebody not named") for p in patients)) or "something not named"
        line = f"{who} — {VERBS.get(a['act'], 'doing something to')}: {whom}"
        if a["unit"] != "not_applicable":
            line += f" (story: {a['unit']})"
        lines.append(line)
    return list(dict.fromkeys(lines)), d["title"]


def make_agents(stage, sheet, ids, size, title):
    batches = []
    for i in ids:
        for b in batches:
            if sum(size[x] for x in b) + size[i] <= build.MAX_KB:
                b.append(i)
                break
        else:
            batches.append([i])
    template = (HERE / "prompt_main.md").read_text(encoding="utf-8")
    folder = RUN / "rendered" / stage.split("-")[0]
    folder.mkdir(parents=True, exist_ok=True)
    for n, b in enumerate(batches, 1):
        agent = f"{stage}-b{n:02d}"
        (RUN / "coders" / agent / "scratch").mkdir(parents=True)
        works = "".join(f"- {i} {title[i]}: `{TOP}/main/packets/{i}/`\n" for i in b)
        (RUN / "coders" / agent / "works.md").write_text(works, encoding="utf-8")
        text = template
        for k, v in (("{AGENT}", agent), ("{RUN}", f"{TOP}/main"), ("{SHEET}", f"{TOP}/{sheet}"), ("{TOP}", TOP), ("{WORKS}", works)):
            text = text.replace(k, v)
        (folder / f"{agent}.md").write_text(text, encoding="utf-8")
    return len(batches)


def main():
    assert not RUN.exists(), "already built"
    frame = read_frame()
    assert len(frame) == 414, len(frame)
    drawn, later, cells, pools, chance = draw(frame)
    tried = [*TRY_CERTAIN, *chance.sample(sorted(drawn), 3)]
    ids = [*CERTAIN, *drawn, *later]
    assert len(set(ids)) == 100
    build.RUN = RUN
    size, title = {}, {}
    for i in ids:
        r = frame[i]
        named, title[i] = name_research(r)
        build.make_packet(i, get_field(r), title[i], r["medium"])
        path = RUN / "packets" / i / "about.json"
        about = json.loads(path.read_text(encoding="utf-8"))
        about = {"imdb_id": i, "title": title[i], "research": about["research"], "named": named, "full_dialogue": about["full_dialogue"]}
        path.write_text(json.dumps(about, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        size[i] = sum(p.stat().st_size for p in path.parent.rglob("*") if p.is_file()) / 1000
    for part, works in (("try", tried), ("read", [i for i in ids if i not in tried and i not in later]), ("later", later)):
        for reader, sheet in SHEETS:
            order = sorted(works)
            chance.shuffle(order)
            print(part, reader, "readers", make_agents(f"{part}-{reader}", sheet, order, size, title))
    n_read = Counter(get_cell(frame[i]) for i in drawn)
    with (HERE / "private/main/works.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(("imdb_id", "title", "field", "portrayal", "medium", "part", "tried", "cell_frame", "kb"))
        for i in ids:
            part = "certain" if i in CERTAIN else "later" if i in later else "drawn"
            w.writerow((i, title[i], get_field(frame[i]), frame[i]["portrayal"], frame[i]["medium"], part, "yes" if i in tried else "no", "not_applicable" if i in CERTAIN else cells[get_cell(frame[i])], round(size[i])))
    (RUN / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    for c in sorted(cells):
        print(c, "frame", cells[c], "left", len(pools[c]), "drawn", n_read[c])
    print("kB now", round(sum(size[i] for i in ids if i not in later)), "kB later", round(sum(size[i] for i in later)), "largest", sorted(((round(s), title[i]) for i, s in size.items()), reverse=True)[:6])


if __name__ == "__main__":
    main()
