"""Part 9: cases by rule. In each group, the four works of v1 with most IMDb votes, one being each (the one in most acts); with the coded evidence.
Groups are facts about the being (definitions.md). Run: uv run runs/explore/technology_subject_and_fear/cases.py"""
import json
from pathlib import Path

import pandas as pd
from common import OUT, read_beings

ROOT = OUT.parents[2]
votes = pd.read_csv(ROOT / "results/why_they_fear_us/v1/inputs/votes.tsv", sep="\t").set_index("imdb_id").num_votes
B, _ = read_beings()
V = B[B["sample"] == "v1"].copy()
V["votes"] = pd.to_numeric(V.imdb_id.map(votes), errors="coerce").fillna(0)
made = V["mode"] == "created"
human, other = V.subject == "human", V.subject.isin(["animal", "other"])
victim = V.victim_of_wrong | (V.fate_just == "no")
threat = V.harms_verdicts.map(lambda s: s not in ("none", "endorsed"))
control = V.used_or_confined & ~V.loss_facts & V.used_verdicts.str.contains("condemned")
GROUPS = {
    "human created, loss of control and no use": made & human & V.loss_facts & ~V.use_facts & threat,
    "not human created, use and no loss of control": made & other & ~V.loss_facts & V.use_facts,
    "human created, use and no loss of control": made & human & ~V.loss_facts & V.use_facts,
    "not human created, loss of control and no use": made & other & V.loss_facts & ~V.use_facts & threat,
    "victim and threat at once": made & victim & threat,
    "breaks free, and the work endorses it": V.breaks_free & (V.breaks_free_verdicts == "endorsed"),
    "breaks free, and the work condemns it": V.breaks_free & V.breaks_free_verdicts.str.contains("condemned"),
    "control that holds, and is condemned": made & control,
    "borderline: human mixed, or animal with the mind of a person": (V.subject == "human mixed") | ((V.subject == "animal") & (V.standing == "person")),
}


def evidence(r):
    base = ROOT / "works/codings" / r.imdb_id
    facts = json.loads((base / "facts.json").read_text())
    warnings = json.loads((base / "warnings.json").read_text())["entries"]
    codes = set(r.codes.split("|"))
    acts = [a for a in facts["actions"] if a["act"] in {"free", "damage", "use", "confine"} and (r.being in a["agents"] or any(q["id"] == r.being for q in a["patients"]))]
    ids = {a["order"] for a in facts["actions"] if r.being in a["agents"] or any(q["id"] == r.being for q in a["patients"])}
    return {"conflict": facts["central_conflict"], "warnings": " / ".join(f"{w['warning']} ({w['stance']}): {w['sentence']}" for w in warnings if w["warning"] in codes and set(w["acts"]) & ids), "acts": " / ".join(f"{a['act']} by {'it' if r.being in a['agents'] else 'others'}: {a['evidence']}" for a in acts[:4])}


rows = []
for name, m in GROUPS.items():
    g = V[m].sort_values(["votes", "imdb_id", "n_touching", "being"], ascending=[False, True, False, True]).drop_duplicates("imdb_id")
    for r in g.head(4).itertuples():
        rows.append({"group": name, "works_in_group": V[m].imdb_id.nunique(), "imdb_id": r.imdb_id, "title": r.title, "year": r.year, "votes": int(r.votes), "being": r.name, "technique": r.technique, "subject": r.subject, "standing": r.standing, "breaks_free": r.breaks_free_verdicts, "harms": r.harms_verdicts, "used": r.used_verdicts, "being_judged": r.verdict} | evidence(r))
pd.DataFrame(rows).to_csv(Path(OUT) / "cases.csv", index=False, lineterminator="\n")
