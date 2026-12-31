"""The pilot's works, packets, batches and prompts. Launches nothing. Writes runs/explore/genetic_therapy/pilot_works.csv, kept away from the coders.
13 works: 7 chosen to test the rules, 4 drawn from the other works that a first reading found to have genetic therapy (organs from clones
included: the curator, 2026-12-29), and 2 that it found to have none (one with only a remedy, one with only repairs).
Run: uv run runs/therapy/build.py"""
import csv, json, random, re, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; RUN = HERE/"pilot"
MAX_KB, MAX_WORKS, SEED = 550, 7, 20261229
CHOSEN = {"tt0076590": "harm beyond the patient", "tt0084684": "treatment and enhancement in one act", "tt0120611": "is it an illness? a cure offered and refused",
    "tt0948470": "one serum for a patient, the healer and a whole city", "tt1263287": "an ordinary operation chosen by a genetic test",
    "tt0078062": "organs from clones made for it",
    "tt0158051": "a favourable one, to see that the sheet can give a positive"}
def rows(p):
    with (ROOT/p).open(encoding="utf-8") as h: return list(csv.DictReader(h))
title = {r["imdb_id"]: f'{r["title"]} ({r["year"]})' for r in rows("results/why_they_fear_us/v1/inputs/codings/works.csv")}
labels = {}
for r in rows("runs/explore/cross_field/therapy_labels.csv"): labels.setdefault(r["imdb_id"], set()).add(r["label"])
therapy = sorted(i for i, k in labels.items() if k & {"T", "P", "S"}); assert len(therapy) == 83 and set(CHOSEN) <= set(therapy)
rng = random.Random(SEED)
why = dict(CHOSEN) | {i: "drawn" for i in rng.sample([i for i in therapy if i not in CHOSEN], 4)}
for k, name in (("D", "only a remedy"), ("U", "only repairs")):
    why[rng.choice(sorted(i for i, x in labels.items() if x - {"X"} == {k}))] = f"no therapy expected: {name}"
assert len(why) == 13
def packet(i, out):
    """Copies what a coder may read of a work; returns its size in kB."""
    out.mkdir(parents=True, exist_ok=True); enr = ROOT/f"works/dossiers/{i}.enrichment.md"
    shutil.copy(ROOT/f"works/dossiers/{i}.md", out/"summary.md"); shutil.copy(enr, out/"enrichment.md"); shutil.copy(ROOT/f"works/codings/{i}/facts.json", out/"facts.json")
    for e in sorted(set(re.findall(r"tt\d{7,8}", enr.read_text(encoding="utf-8")))):
        if (p := ROOT/f"works/dossiers/episodes/{e}.md").exists(): (out/"episodes").mkdir(exist_ok=True); shutil.copy(p, out/"episodes"/p.name)
    return sum(f.stat().st_size for f in out.rglob("*") if f.is_file())/1000
assert not list(RUN.glob("coders/*/tt*.json")), "the pilot has answers: do not rebuild it"
if RUN.exists(): shutil.rmtree(RUN)
size = {i: packet(i, RUN/"packets"/i) for i in why}
ids = sorted(why); rng.shuffle(ids); batches = []
for i in ids:
    for b in batches:
        if len(b) < MAX_WORKS and sum(size[x] for x in b)+size[i] <= MAX_KB: b.append(i); break
    else: batches.append([i])
named = {f"b{n:02d}": b for n, b in enumerate(batches, 1)}
(RUN/"batches.json").write_text(json.dumps(named, indent=1)+"\n", encoding="utf-8")
template = (HERE/"prompt.md").read_text(encoding="utf-8"); (RUN/"rendered/therapy").mkdir(parents=True)
for b, w in named.items():
    for c, order in (("c1", w), ("c2", w[::-1])):
        agent = f"therapy-{b}-{c}"; (RUN/"coders"/agent/"scratch").mkdir(parents=True)
        works = "".join(f"- {i} {title[i]}: `runs/therapy/pilot/packets/{i}/`\n" for i in order)
        (RUN/"coders"/agent/"works.md").write_text(works, encoding="utf-8")
        (RUN/"rendered/therapy"/f"{agent}.md").write_text(template.replace("{AGENT}", agent).replace("{WORKS}", works), encoding="utf-8")
with (ROOT/"runs/explore/genetic_therapy/pilot_works.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("imdb_id","title","why","kB","first_reading")); w.writerows((i, title[i], why[i], round(size[i]), "|".join(sorted(labels[i]))) for i in why)
for i in why: print(i, title[i], "|", why[i], round(size[i]), "kB")
print({b: round(sum(size[i] for i in w)) for b, w in named.items()}, "kB per batch;", 2*len(named), "coders")
