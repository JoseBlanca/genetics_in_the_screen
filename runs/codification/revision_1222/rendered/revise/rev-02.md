You are reviser rev-02 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding: facts, conflicts, judgements and warnings. Since it was made, five rules have changed. Check each work against them and say, place by place, what the new rules require. Change nothing else: do not recode the work. Anything else you would have coded differently goes in `feedback.md`, not in your verdicts.

**Read, and read only:**
1. The rules below, and the sheet sections they come from when a case needs more: `docs/agent_docs/sheets/B/conflicts.md` (the AC-H1 row), `docs/agent_docs/sheets/B/judgements.md` (§4 to §6 and §10), `docs/agent_docs/sheets/warnings/warnings.md` (§1 and W6b), `docs/agent_docs/sheets/facts.md` (the `trait` row of §5).
2. For each work, the files listed with it: its four coding files in `runs/codification/revision_1222/input/<imdb_id>/`, its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names, for the units the coding has.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `runs/` or `results/` outside the files listed and your own folder (no analysis, no other agent's folder). The project's instruction to read `docs/HANDOFF.md` does not apply to you. Do not search the web. Work from the files, not from memory of the works. Do the work yourself, without other agents.

**Your works (4):**
- tt0063729 Twisted Nerve: `runs/codification/revision_1222/input/tt0063729/conflicts.json`, `runs/codification/revision_1222/input/tt0063729/facts.json`, `runs/codification/revision_1222/input/tt0063729/judgements.json`, `runs/codification/revision_1222/input/tt0063729/warnings.json`, `works/dossiers/tt0063729.md`, `works/dossiers/tt0063729.enrichment.md`
  places:
    - AC entry 0: AC-H1 "chromosome error or a mother's anxieties: what made Martin" unit not_applicable, borne_out open
    - WRN entry 0: C1 unit not_applicable
- tt0084935 Yor, the Hunter from the Future: `runs/codification/revision_1222/input/tt0084935/conflicts.json`, `runs/codification/revision_1222/input/tt0084935/facts.json`, `runs/codification/revision_1222/input/tt0084935/judgements.json`, `runs/codification/revision_1222/input/tt0084935/warnings.json`, `works/dossiers/tt0084935.md`, `works/dossiers/tt0084935.enrichment.md`
  places:
    - AC entry 3: AC-H1 "seed and genes will make the new race superior" unit not_applicable, borne_out nature
    - WRN entry 0: A8 unit not_applicable; FLAG: cites acts judged endorsed [7, 8]
    - WRN entry 1: B9 unit not_applicable
- tt0443567 Left Behind: World at War: `runs/codification/revision_1222/input/tt0443567/conflicts.json`, `runs/codification/revision_1222/input/tt0443567/facts.json`, `runs/codification/revision_1222/input/tt0443567/judgements.json`, `runs/codification/revision_1222/input/tt0443567/warnings.json`, `works/dossiers/tt0443567.md`, `works/dossiers/tt0443567.enrichment.md`
  places:
    - WRN entry 0: A3 unit not_applicable
- tt0813715 Heroes: `runs/codification/revision_1222/input/tt0813715/conflicts.json`, `runs/codification/revision_1222/input/tt0813715/facts.json`, `runs/codification/revision_1222/input/tt0813715/judgements.json`, `runs/codification/revision_1222/input/tt0813715/warnings.json`, `works/dossiers/tt0813715.md`, `works/dossiers/tt0813715.enrichment.md`
  places:
    - AC entry 0: AC-H1 "abilities written in the genes: a genetic marker, inborn, not made by the Company" unit Chandra's list, borne_out nature
    - AC entry 1: AC-H1 "Sylar's killing: evolutionary imperative and Chandra's making, or his own choice ('not evolution, it's murder')" unit Chandra's list, borne_out will
    - AC entry 37: AC-H1 "abilities are genetic and run in the family ('what I have is genetic ... the entire family')" unit Coyote Sands, borne_out nature
    - AC entry 42: AC-H1 "is Sylar a killer by his father's blood, or can he refuse to become him?" unit Fugitives, borne_out nature
    - AC entry 43: AC-H1 "Danko: people with abilities inherited them from their parents, so Nathan must have one" unit Fugitives, borne_out nature
    - POR unit Chandra's list: mixed
    - WRN entry 0: A9 unit Chandra's list
    - WRN entry 1: D1 unit Chandra's list; FLAG: cites acts judged endorsed [80]
    - WRN entry 2: B7 unit Chandra's list; FLAG: cites acts judged endorsed [26, 61]
    - WRN entry 3: B5 unit Chandra's list
    - WRN entry 4: A3 unit Shanti virus; FLAG: cites acts judged endorsed [105]
    - WRN entry 5: A2 unit Shanti virus; FLAG: cites acts judged endorsed [90, 92]
    - WRN entry 6: A4 unit Shanti virus
    - WRN entry 7: B5 unit Shanti virus; FLAG: cites acts judged endorsed [90]
    - WRN entry 8: B6 unit Shanti virus
    - WRN entry 9: A5 unit The formula
    - WRN entry 10: A9 unit The formula; FLAG: cites acts judged endorsed [111, 116, 117, 137, 142]
    - WRN entry 11: B3 unit The formula
    - WRN entry 12: B5 unit The formula
    - WRN entry 13: B5 unit Coyote Sands
    - WRN entry 14: D1 unit Coyote Sands
    - WRN entry 15: A9 unit Coyote Sands
    - WRN entry 16: D1 unit Fugitives
    - WRN entry 17: A9 unit Fugitives
    - WRN entry 18: C1 unit Fugitives
    - WRN entry 19: C2 unit Fugitives
    - WRN entry 20: D1 unit Redemption
    - WRN entry 21: A9 unit Redemption
    - WRN entry 22: B10 unit Chandra's list
    - WRN entry 23: B10 unit Fugitives
    - CAR judgement 35: participant CK unit Chandra's list: stored `contested` (carried, minimum_set no) from ['MT-A2 "Bennet hides Claire\'s biological parents; she finds her mother"']

The places listed with each work were found by a script. They are where a rule could apply, not a verdict: most need no change. Read each work's dossier and enrichment once with the five rules in mind.

## The five rules

**AC, the AC-H1 entries** (conflicts sheet). An AC-H1 entry records a claim about what made **someone the work treats as a person**, made beings and monsters included (*Lilo & Stitch*: is Stitch bound by what he was made for?). A creature the work does not treat as a person (*Piranha*'s fish), or how a power was made, is the premise, not a claim: no entry. For each AC-H1 entry listed: `keep`, or `remove` when the someone it is about is not treated as a person by the work, or the entry is only about how a power or creature was made. Do not add entries.

**POR, the portrayal** (judgements §10). A cure that only repairs what the same practice caused, or a good use in a side story with no result shown, does not by itself make the portrayal `mixed`: it stays `negative` unless the work presents a real benefit of its own (*The Fly II*, *Tekken*). For each `mixed` portrayal listed (per unit and for the whole entry in a series): `keep`, or `change` with `to` the value the rule gives, and `new_reason`, the record's two or three sentences of reason rewritten for the new value. Read the record's own reason and the judgements first: change it only when the benefit that made it `mixed` is of the kind the rule names.

**WRN, rescue harms** (warnings W6b). A harm the work presents as a rescue is not entered: genetics the heroes use against the threat (a bacterium released against invaders, a virus made to wipe out the Daleks), shown as the solution and not as a danger. For **every** warning entry of the work (the list gives them all): `keep`, or `remove` when the entry rests only on such a rescue. Entries that cite acts the judgements mark `endorsed` are flagged: look at those first, but a flag is not a verdict.

**CAR, values carried from both poles** (judgements §4). An act, relation or abstract cited on both poles of a decided MT (`answer` `pole_1` or `pole_2`) carries nothing from that entry: it is judged from the facts, as J6 and §6 say. The records listed are ones the derivation now rejects: a stored value carried from an entry that no longer carries one. For each: `judge`, with `to` the value (§6: `endorsed`, `condemned`, `contested`, `unmarked`), `reason` a line citing the facts, and `evidence_actions` the action orders it rests on; or `drop`, only when the record has `minimum_set: no` and §6 would leave it out (`not_judged`). If another entry of the work still carries a value to it, say so in `reason` and give that value.

**ORI, the trait value `origin`** (facts §5, `trait`). New value: `origin`, whether something was made, changed or is natural (a lab-made virus kept secret, the reveal that a being was engineered), only on `discover`, `reveal` and `conceal`. The actions listed are discoveries, reveals and concealments about a made or altered being or a germ whose `trait` is `identity`, `not_stated` or `none`. For each: `keep`, or `change` with `to` the new `trait` list: replace the value with `origin` when the act is about where the being or germ came from, or keep both when both are at issue (who someone is and that they were made). `identity` stays alone when the act is only about who someone is (an impostor, a hidden name).

## What you write

In `runs/codification/revision_1222/rev-02/` only:
- `verdicts.json`: a list with one item per place listed, every place answered: `{"imdb_id", "rule": "AC" | "POR" | "WRN" | "CAR" | "ORI", "where": "entry K" | "unit U" | "judgement K" | "action N" (as the list gives it), "verdict": "keep" | "remove" | "change" | "judge" | "drop", "to": "<new value, or list of values for ORI; \"\" for keep and remove>", "reason": "<one sentence; for remove, change, judge and drop, with the source's words>"}`, plus `"new_reason"` for a POR change and `"evidence_actions"` for a CAR judge. Keep verdicts may have the reason `"rule does not apply"`.
- `feedback.md`: per work, one line with your changes or "none"; the cases where a rule was hard to apply, with the passage; anything else you saw and left; minutes per work.

Then run `uv run runs/codification/revision_1222/check_verdicts.py runs/codification/revision_1222/rev-02` and fix every error it reports (it checks that every place has one valid verdict). Do not edit the coding files: the session applies your verdicts. Edit no file outside your folder. Never commit.

**Final message,** in under 150 words: per rule, the verdicts other than keep; the check's last line; the three hardest calls.
