"""Render the split-by-storyline prompts for Heroes' conflicts and judgements stages.

uv run runs/codification/trial100/heroes_split/render_split.py conflicts|judgements
Takes the driver's rendered b19 prompts and points them at this folder, one team per storyline group.
"""
import re, sys
from pathlib import Path

T = Path(__file__).resolve().parent
TRIAL = T.parent
ROOT = TRIAL.parents[2]
REL = "runs/codification/trial100/heroes_split"
GROUPS = {"A": ["Chandra's list"], "B": ["Shanti virus", "The formula"],
          "C": ["Coyote Sands", "Fugitives", "Redemption"]}
FACTS = f"{REL}/facts/heroes-facts-join/tt0813715.facts.json"
CONFLICTS = f"{REL}/conflicts/joined/tt0813715.conflicts.json"


def episodes(units):
    enr = (ROOT / "works/dossiers/tt0813715.enrichment.md").read_text()
    seen = []
    for line in enr.splitlines():
        if line.startswith('| "'):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if re.match(r'"([^"]+)"', cells[0]).group(1) in units:
                for e, t in re.findall(r"(S\dE\d+) (tt\d+)", cells[3]):
                    if t not in [x[1] for x in seen]:
                        seen.append((e, t))
    return ", ".join(f"{e} `{t}`" for e, t in seen)


def part(stage, units):
    labels = ", ".join(f'"{u}"' for u in units)
    others = "the other storylines"
    s = (f"\n**Your part of the series.** *Heroes* is long, so it is split by storyline and each storyline "
         f"group has its own team. You code only the units {labels}: every {'entry' if stage == 'conflicts' else 'item'} "
         f"you write carries one of these unit labels; {others} are coded by other teams (you may read the rest of "
         f"the fact coding for context, but write nothing for its other units). Read **every one** of these "
         f"episode dossiers in `works/dossiers/episodes/` (`<id>.md`, and `<id>.enrichment.md` where it exists), "
         f"in full: {episodes(units)}.\n")
    if stage == "judgements":
        s += ("In `units` list only your units. Write `portrayal` rows for your units, plus one row with unit "
              "`not_applicable` giving the portrayal of genetics across your storylines only (a joiner writes the "
              "whole series' row from the three parts); write `intervention_outcome` likewise for your storylines "
              "only, and say so in its reason.\n")
    return s


def render(stage):
    short = stage[:4]
    old = f"rendered/{stage}/{short}-p2-b19-chosen-"
    for g, units in GROUPS.items():
        for role in ("c1", "c2", "adj"):
            text = (TRIAL / f"{old}{role}.md").read_text()
            name = f"heroes-{short}-{g}-{role}"
            folder = f"{REL}/{stage}/{name}"
            text = text.replace(f"{short}-p2-b19-chosen-{role}", name)
            text = text.replace(f"runs/codification/trial100/{stage}/B/{name}", folder)
            for r in ("c1", "c2"):
                text = text.replace(f"runs/codification/trial100/{stage}/B/{short}-p2-b19-chosen-{r}/",
                                    f"{REL}/{stage}/heroes-{short}-{g}-{r}/")
            text = text.replace("runs/codification/trial100/facts/fact-p2-b19-c1/tt0813715.facts.json", FACTS)
            text = text.replace("runs/codification/trial100/conflicts/B/conf-p2-b19-chosen-rev/tt0813715.conflicts.json", CONFLICTS)
            assert "b19" not in text, (name, [l for l in text.splitlines() if "b19" in l])
            text = text.replace("\n**Procedure", part(stage, units) + "\n**Procedure", 1) if role != "adj" else \
                text.replace("\n**How to decide", part(stage, units) + "\n**How to decide", 1)
            assert "Your part of the series" in text
            (T / "prompts" / f"{name}.md").write_text(text)
            (T / stage / name / "scratch").mkdir(parents=True, exist_ok=True)
            print(name)


render(sys.argv[1])
