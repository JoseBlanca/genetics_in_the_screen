"""Draw the pilot's 60 works and write the coders' prompts. Reads the exploration's beings.csv, works.csv and the fact codings.
Writes works.json, agents.txt, main/rendered/being_pilot/*.md and each coder's folder. Run once: uv run runs/being_pilot/make.py"""
import json
import random
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = HERE.parent / "explore/technology_subject_and_fear"
SEED = 20261228
QUOTAS = {"animal, person's mind": 12, "part-human": 10, "other": 6, "animal": 12, "people only": 20}  # drawn in this order: the scarcest first
MAX_BEINGS, BATCHES = 3, 6
ARMS = {"being": "being.md", "wpeople": "warning_people.md", "wbeings": "warning_beings.md"}


def main():
    beings = pd.read_csv(SOURCE / "beings.csv", keep_default_na=False, dtype={"mind": str})
    works = pd.read_csv(SOURCE / "works.csv", keep_default_na=False).set_index("imdb_id")
    beings = beings[(beings["sample"] == "v1") & ~beings.subject.isin(["plant", "microbe"])]
    large = beings[beings.roles.str.contains("protagonist|antagonist|supporting")]
    of = lambda m: set(large[m].imdb_id)  # noqa: E731
    animal, person = large.subject == "animal", large.mind.str.contains("person")
    pools = {"animal, person's mind": of(animal & person), "part-human": of(large.subject == "human mixed"), "other": of(large.subject == "other"), "animal": of(animal & ~person),
             "people only": of(large.subject == "human") - set(beings[beings.subject != "human"].imdb_id)}
    rng, drawn = random.Random(SEED), {}
    for group, n in QUOTAS.items():
        left = sorted(pools[group] - set(drawn))
        print(group, "available", len(pools[group]), "left", len(left), "drawn", n)
        drawn |= dict.fromkeys(rng.sample(left, n), group)
    order = sorted(drawn)
    rng.shuffle(order)
    subject = {"animal, person's mind": "animal", "animal": "animal", "part-human": "human mixed", "other": "other", "people only": "human"}
    plan = {}
    for k, i in enumerate(order):
        b = large[large.imdb_id == i].assign(first=lambda f, i=i: f.subject != subject[drawn[i]]).sort_values(["first", "n_touching", "being"], ascending=[True, False, True]).head(MAX_BEINGS)
        facts = json.loads((ROOT / "works/codings" / i / "facts.json").read_text(encoding="utf-8"))
        listed = []
        for r in b.itertuples():
            how = [a["evidence"] for a in facts["actions"] if any(q["id"] == r.being and (q["role"], a["act"]) in {("product", "create"), ("affected", "modify")} for q in a["patients"])]
            listed.append({"id": r.being, "name": r.name, "how": how[0] if isinstance(how[0], str) else how[0][0]})
        plan[i] = {"title": works.title[i], "year": int(works.year[i]), "type": works.type[i], "group": drawn[i], "batch": k % BATCHES + 1, "beings": listed}
    (HERE / "works.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    template = (HERE / "prompt.template.md").read_text(encoding="utf-8")
    rendered = HERE / "main/rendered/being_pilot"
    rendered.mkdir(parents=True)
    agents = []
    for batch in range(1, BATCHES + 1):
        for arm, sheet in ARMS.items():
            for c in (1, 2):
                agent = f"{arm}-b{batch}-c{c}"
                out = HERE / "main/coders" / agent
                out.mkdir(parents=True)
                mine = [i for i in order if plan[i]["batch"] == batch]
                if c == 2:  # the second coder reads them the other way round
                    mine = mine[::-1]
                lines = []
                for i in mine:
                    files = [f"works/dossiers/{i}{x}.md" for x in ("", ".enrichment") if (ROOT / f"works/dossiers/{i}{x}.md").exists()]
                    lines.append(f"- {i} · {plan[i]['title']} ({plan[i]['year']}, {plan[i]['type']}): " + ", ".join(f"`{f}`" for f in files))
                    if arm == "being":
                        lines += [f"  - being `{b['id']}`: {b['name']}. Made or changed: {b['how']}" for b in plan[i]["beings"]]
                (out / "works.json").write_text(json.dumps({i: [b["id"] for b in plan[i]["beings"]] if arm == "being" else [] for i in mine}), encoding="utf-8")
                text = template
                for k, v in {"{AGENT}": agent, "{SHEET}": sheet, "{N}": str(len(mine)), "{WORKS}": "\n".join(lines), "{OUTDIR}": f"runs/being_pilot/main/coders/{agent}", "{SERIES}": "the stories your beings appear in" if arm == "being" else "its genetic stories"}.items():
                    text = text.replace(k, v)
                (rendered / f"{agent}.md").write_text(text, encoding="utf-8")
                agents.append(agent)
    (HERE / "agents.txt").write_text("\n".join(agents) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
