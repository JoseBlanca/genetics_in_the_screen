You are reviser rev-04 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding: facts, conflicts, judgements and warnings. Since it was made, five rules have changed. Check each work against them and say, place by place, what the new rules require. Change nothing else: do not recode the work. Anything else you would have coded differently goes in `feedback.md`, not in your verdicts.

**Read, and read only:**
1. The rules below, and the sheet sections they come from when a case needs more: `docs/agent_docs/sheets/B/conflicts.md` (the AC-H1 row), `docs/agent_docs/sheets/B/judgements.md` (§4 to §6 and §10), `docs/agent_docs/sheets/warnings/warnings.md` (§1 and W6b), `docs/agent_docs/sheets/facts.md` (the `trait` row of §5).
2. For each work, the files listed with it: its four coding files in `runs/codification/revision_1222/input/<imdb_id>/`, its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names, for the units the coding has.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `runs/` or `results/` outside the files listed and your own folder (no analysis, no other agent's folder). The project's instruction to read `docs/HANDOFF.md` does not apply to you. Do not search the web. Work from the files, not from memory of the works. Do the work yourself, without other agents.

**Your works (5):**
- tt0002241 Heredity: `runs/codification/revision_1222/input/tt0002241/conflicts.json`, `runs/codification/revision_1222/input/tt0002241/facts.json`, `runs/codification/revision_1222/input/tt0002241/judgements.json`, `runs/codification/revision_1222/input/tt0002241/warnings.json`, `works/dossiers/tt0002241.md`, `works/dossiers/tt0002241.enrichment.md`
  places:
    - AC entry 0: AC-H1 "the son's inherited Indian character" unit not_applicable, borne_out nature
    - WRN entry 0: D2 unit not_applicable
- tt0003890 The Escape: `runs/codification/revision_1222/input/tt0003890/conflicts.json`, `runs/codification/revision_1222/input/tt0003890/facts.json`, `runs/codification/revision_1222/input/tt0003890/judgements.json`, `runs/codification/revision_1222/input/tt0003890/warnings.json`, `works/dossiers/tt0003890.md`, `works/dossiers/tt0003890.enrichment.md`
  places:
    - AC entry 0: AC-H1 "what made Larry cruel: his nature or his father" unit not_applicable, borne_out together
- tt0059914 Wild, Wild Planet: `runs/codification/revision_1222/input/tt0059914/conflicts.json`, `runs/codification/revision_1222/input/tt0059914/facts.json`, `runs/codification/revision_1222/input/tt0059914/judgements.json`, `runs/codification/revision_1222/input/tt0059914/warnings.json`, `works/dossiers/tt0059914.md`, `works/dossiers/tt0059914.enrichment.md`
  places:
    - WRN entry 0: B5 unit not_applicable
    - WRN entry 1: A8 unit not_applicable; FLAG: cites acts judged endorsed [4]
    - WRN entry 2: A6 unit not_applicable
- tt6034774 Loophole: `runs/codification/revision_1222/input/tt6034774/conflicts.json`, `runs/codification/revision_1222/input/tt6034774/facts.json`, `runs/codification/revision_1222/input/tt6034774/judgements.json`, `runs/codification/revision_1222/input/tt6034774/warnings.json`, `works/dossiers/tt6034774.md`, `works/dossiers/tt6034774.enrichment.md`
  places:
    - AC entry 0: AC-H1 "does a gene make its carriers violent" unit not_applicable, borne_out will
    - WRN entry 0: C1 unit not_applicable; FLAG: cites acts judged endorsed [16]
    - WRN entry 1: B7 unit not_applicable
    - WRN entry 2: B6 unit not_applicable
- tt6045840 Black Lightning: `runs/codification/revision_1222/input/tt6045840/conflicts.json`, `runs/codification/revision_1222/input/tt6045840/facts.json`, `runs/codification/revision_1222/input/tt6045840/judgements.json`, `runs/codification/revision_1222/input/tt6045840/warnings.json`, `works/dossiers/tt6045840.md`, `works/dossiers/tt6045840.enrichment.md`
  places:
    - AC entry 9: AC-H1 "the meta-gene and stable powers come down the family line" unit Inheritance, borne_out nature
    - POR unit Occupation: mixed
    - WRN entry 0: B5 unit Pod children
    - WRN entry 1: A6 unit Pod children; FLAG: cites acts judged endorsed [22, 23]
    - WRN entry 2: B3 unit Pod children; FLAG: cites acts judged endorsed [34]
    - WRN entry 3: B8 unit Pod children; FLAG: cites acts judged endorsed [15, 21]
    - WRN entry 4: D1 unit Pod children
    - WRN entry 5: B3 unit Convict metas
    - WRN entry 6: A6 unit Convict metas
    - WRN entry 7: B5 unit Inheritance
    - WRN entry 8: A7 unit Inheritance
    - WRN entry 9: B7 unit Occupation
    - WRN entry 10: B3 unit Occupation; FLAG: cites acts judged endorsed [55]
    - WRN entry 11: A4 unit Occupation
    - WRN entry 12: A6 unit Occupation
    - WRN entry 13: B8 unit Occupation
    - WRN entry 14: B6 unit Harvesting; FLAG: cites acts judged endorsed [81, 84]
    - WRN entry 15: A4 unit Harvesting; FLAG: cites acts judged endorsed [85]
    - WRN entry 16: B8 unit Harvesting
    - WRN entry 17: D1 unit Harvesting
    - WRN entry 18: C2 unit Rebuilt Jennifer
    - WRN entry 19: B10 unit Inheritance; FLAG: cites acts judged endorsed [18, 79]
    - ORI action 74: discover, trait ['identity'], made patients ['EN']
    - ORI action 83: discover, trait ['identity'], made patients ['EN']

The places listed with each work were found by a script. They are where a rule could apply, not a verdict: most need no change. Read each work's dossier and enrichment once with the five rules in mind.

## The five rules

**AC, the AC-H1 entries** (conflicts sheet). An AC-H1 entry records a claim about what made **someone the work treats as a person**, made beings and monsters included (*Lilo & Stitch*: is Stitch bound by what he was made for?). A creature the work does not treat as a person (*Piranha*'s fish), or how a power was made, is the premise, not a claim: no entry. For each AC-H1 entry listed: `keep`, or `remove` when the someone it is about is not treated as a person by the work, or the entry is only about how a power or creature was made. Do not add entries.

**POR, the portrayal** (judgements §10). A cure that only repairs what the same practice caused, or a good use in a side story with no result shown, does not by itself make the portrayal `mixed`: it stays `negative` unless the work presents a real benefit of its own (*The Fly II*, *Tekken*). For each `mixed` portrayal listed (per unit and for the whole entry in a series): `keep`, or `change` with `to` the value the rule gives, and `new_reason`, the record's two or three sentences of reason rewritten for the new value. Read the record's own reason and the judgements first: change it only when the benefit that made it `mixed` is of the kind the rule names.

**WRN, rescue harms** (warnings W6b). A harm the work presents as a rescue is not entered: genetics the heroes use against the threat (a bacterium released against invaders, a virus made to wipe out the Daleks), shown as the solution and not as a danger. For **every** warning entry of the work (the list gives them all): `keep`, or `remove` when the entry rests only on such a rescue. Entries that cite acts the judgements mark `endorsed` are flagged: look at those first, but a flag is not a verdict.

**CAR, values carried from both poles** (judgements §4). An act, relation or abstract cited on both poles of a decided MT (`answer` `pole_1` or `pole_2`) carries nothing from that entry: it is judged from the facts, as J6 and §6 say. The records listed are ones the derivation now rejects: a stored value carried from an entry that no longer carries one. For each: `judge`, with `to` the value (§6: `endorsed`, `condemned`, `contested`, `unmarked`), `reason` a line citing the facts, and `evidence_actions` the action orders it rests on; or `drop`, only when the record has `minimum_set: no` and §6 would leave it out (`not_judged`). If another entry of the work still carries a value to it, say so in `reason` and give that value.

**ORI, the trait value `origin`** (facts §5, `trait`). New value: `origin`, whether something was made, changed or is natural (a lab-made virus kept secret, the reveal that a being was engineered), only on `discover`, `reveal` and `conceal`. The actions listed are discoveries, reveals and concealments about a made or altered being or a germ whose `trait` is `identity`, `not_stated` or `none`. For each: `keep`, or `change` with `to` the new `trait` list: replace the value with `origin` when the act is about where the being or germ came from, or keep both when both are at issue (who someone is and that they were made). `identity` stays alone when the act is only about who someone is (an impostor, a hidden name).

## What you write

In `runs/codification/revision_1222/rev-04/` only:
- `verdicts.json`: a list with one item per place listed, every place answered: `{"imdb_id", "rule": "AC" | "POR" | "WRN" | "CAR" | "ORI", "where": "entry K" | "unit U" | "judgement K" | "action N" (as the list gives it), "verdict": "keep" | "remove" | "change" | "judge" | "drop", "to": "<new value, or list of values for ORI; \"\" for keep and remove>", "reason": "<one sentence; for remove, change, judge and drop, with the source's words>"}`, plus `"new_reason"` for a POR change and `"evidence_actions"` for a CAR judge. Keep verdicts may have the reason `"rule does not apply"`.
- `feedback.md`: per work, one line with your changes or "none"; the cases where a rule was hard to apply, with the passage; anything else you saw and left; minutes per work.

Then run `uv run runs/codification/revision_1222/check_verdicts.py runs/codification/revision_1222/rev-04` and fix every error it reports (it checks that every place has one valid verdict). Do not edit the coding files: the session applies your verdicts. Edit no file outside your folder. Never commit.

**Final message,** in under 150 words: per rule, the verdicts other than keep; the check's last line; the three hardest calls.
