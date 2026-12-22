You are reviser rev-05 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding: facts, conflicts, judgements and warnings. Since it was made, five rules have changed. Check each work against them and say, place by place, what the new rules require. Change nothing else: do not recode the work. Anything else you would have coded differently goes in `feedback.md`, not in your verdicts.

**Read, and read only:**
1. The rules below, and the sheet sections they come from when a case needs more: `docs/agent_docs/sheets/B/conflicts.md` (the AC-H1 row), `docs/agent_docs/sheets/B/judgements.md` (§4 to §6 and §10), `docs/agent_docs/sheets/warnings/warnings.md` (§1 and W6b), `docs/agent_docs/sheets/facts.md` (the `trait` row of §5).
2. For each work, the files listed with it: its four coding files in `runs/codification/revision_1222/input/<imdb_id>/`, its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names, for the units the coding has.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `runs/` or `results/` outside the files listed and your own folder (no analysis, no other agent's folder). The project's instruction to read `docs/HANDOFF.md` does not apply to you. Do not search the web. Work from the files, not from memory of the works. Do the work yourself, without other agents.

**Your works (5):**
- tt1160419 Dune: `runs/codification/revision_1222/input/tt1160419/conflicts.json`, `runs/codification/revision_1222/input/tt1160419/facts.json`, `runs/codification/revision_1222/input/tt1160419/judgements.json`, `runs/codification/revision_1222/input/tt1160419/warnings.json`, `works/dossiers/tt1160419.md`, `works/dossiers/tt1160419.enrichment.md`
  places:
    - AC entry 2: AC-H1 "Paul's power inherited from crossed bloodlines" unit not_applicable, borne_out nature
    - WRN entry 0: B1 unit not_applicable; FLAG: cites acts judged endorsed [9]
    - WRN entry 1: A9 unit not_applicable; FLAG: cites acts judged endorsed [9]
- tt12327578 Star Trek: Strange New Worlds: `runs/codification/revision_1222/input/tt12327578/conflicts.json`, `runs/codification/revision_1222/input/tt12327578/facts.json`, `runs/codification/revision_1222/input/tt12327578/judgements.json`, `runs/codification/revision_1222/input/tt12327578/warnings.json`, `works/dossiers/tt12327578.md`, `works/dossiers/tt12327578.enrichment.md`
  places:
    - AC entry 6: AC-H1 "are the modified dangerous by their genes?" unit Una and the Illyrians, borne_out not_nature
    - AC entry 7: AC-H1 "does Khan's heredity make La'An a monster?" unit La'An and Khan's inheritance, borne_out together
    - AC entry 12: AC-H1 "can a human do what only Vulcans are said to do?" unit S2E5 "Charades", borne_out will
    - AC entry 15: AC-H1 "La'An's aggression put down to Khan's inheritance" unit S3E8 "Four-and-a-Half Vulcans", borne_out nature
    - AC entry 23: AC-H1 "Batel's mixed body makes her the sentry she has always been" unit Batel, human-Gorn hybrid, borne_out nature
    - POR unit S2E5 "Charades": mixed
    - POR unit S3E8 "Four-and-a-Half Vulcans": mixed
    - POR unit not_applicable: mixed
    - WRN entry 0: D1 unit Una and the Illyrians
    - WRN entry 1: B10 unit Una and the Illyrians
    - WRN entry 2: A8 unit Una and the Illyrians
    - WRN entry 3: C1 unit La'An and Khan's inheritance; FLAG: cites acts judged endorsed [26]
    - WRN entry 4: A8 unit La'An and Khan's inheritance
    - WRN entry 5: B10 unit S2E5 "Charades"; FLAG: cites acts judged endorsed [35]
    - WRN entry 6: A5 unit S3E8 "Four-and-a-Half Vulcans"
    - WRN entry 7: A5 unit Batel, human-Gorn hybrid; FLAG: cites acts judged endorsed [44, 57]
    - WRN entry 8: D2 unit S2E5 "Charades"; FLAG: cites acts judged endorsed [37]
    - CAR judgement 54: relation TP partner_of SP unit S2E5 "Charades": stored `contested` (carried, minimum_set no) from ['MT-A2 "Spock\'s change hidden from T\'Pring and her family"']
    - CAR judgement 55: participant KS1 unit S2E5 "Charades": stored `contested` (carried, minimum_set no) from ['MT-A2 "Spock\'s change hidden from T\'Pring and her family"']
    - ORI action 55: discover, trait ['identity', 'whole_genome'], made patients ['BA']
- tt1234462 The Pilot Episode Sanction: `runs/codification/revision_1222/input/tt1234462/conflicts.json`, `runs/codification/revision_1222/input/tt1234462/facts.json`, `runs/codification/revision_1222/input/tt1234462/judgements.json`, `runs/codification/revision_1222/input/tt1234462/warnings.json`, `works/dossiers/tt1234462.md`, `works/dossiers/tt1234462.enrichment.md`
  places:
    - WRN entry 0: B3 unit not_applicable
    - WRN entry 1: B4 unit not_applicable
    - WRN entry 2: A1 unit not_applicable
    - ORI action 7: discover, trait ['identity'], made patients ['SP']
- tt1461321 Night of Desirable Objects: `runs/codification/revision_1222/input/tt1461321/conflicts.json`, `runs/codification/revision_1222/input/tt1461321/facts.json`, `runs/codification/revision_1222/input/tt1461321/judgements.json`, `runs/codification/revision_1222/input/tt1461321/warnings.json`, `works/dossiers/tt1461321.md`, `works/dossiers/tt1461321.enrichment.md`
  places:
    - WRN entry 0: A5 unit not_applicable; FLAG: cites acts judged endorsed [4, 13]
    - CAR judgement 14: participant PR unit not_applicable: stored `condemned` (overridden, minimum_set no) from ["MT-A1 'altering the unborn son so he can survive'"]
- tt18412256 Alien: Romulus: `runs/codification/revision_1222/input/tt18412256/conflicts.json`, `runs/codification/revision_1222/input/tt18412256/facts.json`, `runs/codification/revision_1222/input/tt18412256/judgements.json`, `runs/codification/revision_1222/input/tt18412256/warnings.json`, `works/dossiers/tt18412256.md`, `works/dossiers/tt18412256.enrichment.md`
  places:
    - WRN entry 0: A1 unit not_applicable; FLAG: cites acts judged endorsed [13]
    - WRN entry 1: A5 unit not_applicable; FLAG: cites acts judged endorsed [19]
    - WRN entry 2: A6 unit not_applicable
    - WRN entry 3: B1 unit not_applicable

The places listed with each work were found by a script. They are where a rule could apply, not a verdict: most need no change. Read each work's dossier and enrichment once with the five rules in mind.

## The five rules

**AC, the AC-H1 entries** (conflicts sheet). An AC-H1 entry records a claim about what made **someone the work treats as a person**, made beings and monsters included (*Lilo & Stitch*: is Stitch bound by what he was made for?). A creature the work does not treat as a person (*Piranha*'s fish), or how a power was made, is the premise, not a claim: no entry. For each AC-H1 entry listed: `keep`, or `remove` when the someone it is about is not treated as a person by the work, or the entry is only about how a power or creature was made. Do not add entries.

**POR, the portrayal** (judgements §10). A cure that only repairs what the same practice caused, or a good use in a side story with no result shown, does not by itself make the portrayal `mixed`: it stays `negative` unless the work presents a real benefit of its own (*The Fly II*, *Tekken*). For each `mixed` portrayal listed (per unit and for the whole entry in a series): `keep`, or `change` with `to` the value the rule gives, and `new_reason`, the record's two or three sentences of reason rewritten for the new value. Read the record's own reason and the judgements first: change it only when the benefit that made it `mixed` is of the kind the rule names.

**WRN, rescue harms** (warnings W6b). A harm the work presents as a rescue is not entered: genetics the heroes use against the threat (a bacterium released against invaders, a virus made to wipe out the Daleks), shown as the solution and not as a danger. For **every** warning entry of the work (the list gives them all): `keep`, or `remove` when the entry rests only on such a rescue. Entries that cite acts the judgements mark `endorsed` are flagged: look at those first, but a flag is not a verdict.

**CAR, values carried from both poles** (judgements §4). An act, relation or abstract cited on both poles of a decided MT (`answer` `pole_1` or `pole_2`) carries nothing from that entry: it is judged from the facts, as J6 and §6 say. The records listed are ones the derivation now rejects: a stored value carried from an entry that no longer carries one. For each: `judge`, with `to` the value (§6: `endorsed`, `condemned`, `contested`, `unmarked`), `reason` a line citing the facts, and `evidence_actions` the action orders it rests on; or `drop`, only when the record has `minimum_set: no` and §6 would leave it out (`not_judged`). If another entry of the work still carries a value to it, say so in `reason` and give that value.

**ORI, the trait value `origin`** (facts §5, `trait`). New value: `origin`, whether something was made, changed or is natural (a lab-made virus kept secret, the reveal that a being was engineered), only on `discover`, `reveal` and `conceal`. The actions listed are discoveries, reveals and concealments about a made or altered being or a germ whose `trait` is `identity`, `not_stated` or `none`. For each: `keep`, or `change` with `to` the new `trait` list: replace the value with `origin` when the act is about where the being or germ came from, or keep both when both are at issue (who someone is and that they were made). `identity` stays alone when the act is only about who someone is (an impostor, a hidden name).

## What you write

In `runs/codification/revision_1222/rev-05/` only:
- `verdicts.json`: a list with one item per place listed, every place answered: `{"imdb_id", "rule": "AC" | "POR" | "WRN" | "CAR" | "ORI", "where": "entry K" | "unit U" | "judgement K" | "action N" (as the list gives it), "verdict": "keep" | "remove" | "change" | "judge" | "drop", "to": "<new value, or list of values for ORI; \"\" for keep and remove>", "reason": "<one sentence; for remove, change, judge and drop, with the source's words>"}`, plus `"new_reason"` for a POR change and `"evidence_actions"` for a CAR judge. Keep verdicts may have the reason `"rule does not apply"`.
- `feedback.md`: per work, one line with your changes or "none"; the cases where a rule was hard to apply, with the passage; anything else you saw and left; minutes per work.

Then run `uv run runs/codification/revision_1222/check_verdicts.py runs/codification/revision_1222/rev-05` and fix every error it reports (it checks that every place has one valid verdict). Do not edit the coding files: the session applies your verdicts. Edit no file outside your folder. Never commit.

**Final message,** in under 150 words: per rule, the verdicts other than keep; the check's last line; the three hardest calls.
