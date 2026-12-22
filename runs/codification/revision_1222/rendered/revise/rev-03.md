You are reviser rev-03 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding: facts, conflicts, judgements and warnings. Since it was made, five rules have changed. Check each work against them and say, place by place, what the new rules require. Change nothing else: do not recode the work. Anything else you would have coded differently goes in `feedback.md`, not in your verdicts.

**Read, and read only:**
1. The rules below, and the sheet sections they come from when a case needs more: `docs/agent_docs/sheets/B/conflicts.md` (the AC-H1 row), `docs/agent_docs/sheets/B/judgements.md` (§4 to §6 and §10), `docs/agent_docs/sheets/warnings/warnings.md` (§1 and W6b), `docs/agent_docs/sheets/facts.md` (the `trait` row of §5).
2. For each work, the files listed with it: its four coding files in `runs/codification/revision_1222/input/<imdb_id>/`, its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names, for the units the coding has.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `runs/` or `results/` outside the files listed and your own folder (no analysis, no other agent's folder). The project's instruction to read `docs/HANDOFF.md` does not apply to you. Do not search the web. Work from the files, not from memory of the works. Do the work yourself, without other agents.

**Your works (4):**
- tt0020549 The Very Idea: `runs/codification/revision_1222/input/tt0020549/conflicts.json`, `runs/codification/revision_1222/input/tt0020549/facts.json`, `runs/codification/revision_1222/input/tt0020549/judgements.json`, `runs/codification/revision_1222/input/tt0020549/warnings.json`, `works/dossiers/tt0020549.md`, `works/dossiers/tt0020549.enrichment.md`
  places:
    - AC entry 0: AC-H1 "selected parents breed a better child" unit not_applicable, borne_out open
    - WRN entry 0: C3 unit not_applicable; FLAG: cites acts judged endorsed [5]
- tt0066349 Secrets of Sex: `runs/codification/revision_1222/input/tt0066349/conflicts.json`, `runs/codification/revision_1222/input/tt0066349/facts.json`, `runs/codification/revision_1222/input/tt0066349/judgements.json`, `runs/codification/revision_1222/input/tt0066349/warnings.json`, `works/dossiers/tt0066349.md`, `works/dossiers/tt0066349.enrichment.md`
  places:
    - AC entry 1: AC-H1 "the defective gene decides the child's fate" unit not_applicable, borne_out nature
    - POR unit not_applicable: mixed
    - WRN entry 0: other unit not_applicable
- tt0094739 Big Business: `runs/codification/revision_1222/input/tt0094739/conflicts.json`, `runs/codification/revision_1222/input/tt0094739/facts.json`, `runs/codification/revision_1222/input/tt0094739/judgements.json`, `runs/codification/revision_1222/input/tt0094739/warnings.json`, `works/dossiers/tt0094739.md`, `works/dossiers/tt0094739.enrichment.md`
  places:
    - AC entry 0: AC-H1 "twins swapped at birth: does birth or upbringing decide who they are?" unit not_applicable, borne_out nature
- tt0374455 Stargate Atlantis: `runs/codification/revision_1222/input/tt0374455/conflicts.json`, `runs/codification/revision_1222/input/tt0374455/facts.json`, `runs/codification/revision_1222/input/tt0374455/judgements.json`, `runs/codification/revision_1222/input/tt0374455/warnings.json`, `works/dossiers/tt0374455.md`, `works/dossiers/tt0374455.enrichment.md`
  places:
    - AC entry 0: AC-H1 "the gene, not training, decides who works Ancient technology" unit ATA gene, borne_out nature
    - AC entry 7: AC-H1 "Teyla's gift is Wraith DNA in her blood" unit The Gift, borne_out nature
    - AC entry 12: AC-H1 "a Wraith raised or made human stays a Wraith" unit Retrovirus, borne_out nature
    - AC entry 26: AC-H1 "what made Michael: the experiment or his own vengeance" unit Michael's hybrids, borne_out together
    - POR unit Keller's gene therapy: mixed
    - WRN entry 0: A4 unit ATA gene
    - WRN entry 1: B1 unit ATA gene; FLAG: cites acts judged endorsed [35]
    - WRN entry 2: B6 unit ATA gene
    - WRN entry 3: B5 unit The Gift
    - WRN entry 4: D1 unit The Gift
    - WRN entry 5: A8 unit The Gift
    - WRN entry 6: A5 unit Retrovirus; FLAG: cites acts judged endorsed [30]
    - WRN entry 7: B5 unit Retrovirus; FLAG: cites acts judged endorsed [62]
    - WRN entry 8: A7 unit Retrovirus; FLAG: cites acts judged endorsed [49]
    - WRN entry 9: A3 unit Retrovirus; FLAG: cites acts judged endorsed [55, 62]
    - WRN entry 10: D1 unit Retrovirus
    - WRN entry 11: A6 unit Tao of Rodney; FLAG: cites acts judged endorsed [70]
    - WRN entry 12: A1 unit Michael's hybrids; FLAG: cites acts judged endorsed [101]
    - WRN entry 13: A3 unit Michael's hybrids
    - WRN entry 14: A6 unit Michael's hybrids; FLAG: cites acts judged endorsed [98]
    - WRN entry 15: A7 unit Michael's hybrids
    - WRN entry 16: A8 unit Michael's hybrids
    - WRN entry 17: B3 unit Michael's hybrids
    - WRN entry 18: B4 unit Michael's hybrids
    - WRN entry 19: B6 unit Michael's hybrids
    - WRN entry 20: C2 unit Michael's hybrids; FLAG: cites acts judged endorsed [90]
    - WRN entry 21: B3 unit Spoils of War; FLAG: cites acts judged endorsed [83]
    - WRN entry 22: A6 unit Keller's gene therapy; FLAG: cites acts judged endorsed [116]
    - WRN entry 23: A3 unit Keller's gene therapy
    - WRN entry 24: A6 unit The Lost Tribe
    - WRN entry 25: B5 unit The Lost Tribe; FLAG: cites acts judged endorsed [107]
    - WRN entry 26: B10 unit Retrovirus; FLAG: cites acts judged endorsed [46, 55]
    - ORI action 88: discover, trait ['identity'], made patients ['BC']

The places listed with each work were found by a script. They are where a rule could apply, not a verdict: most need no change. Read each work's dossier and enrichment once with the five rules in mind.

## The five rules

**AC, the AC-H1 entries** (conflicts sheet). An AC-H1 entry records a claim about what made **someone the work treats as a person**, made beings and monsters included (*Lilo & Stitch*: is Stitch bound by what he was made for?). A creature the work does not treat as a person (*Piranha*'s fish), or how a power was made, is the premise, not a claim: no entry. For each AC-H1 entry listed: `keep`, or `remove` when the someone it is about is not treated as a person by the work, or the entry is only about how a power or creature was made. Do not add entries.

**POR, the portrayal** (judgements §10). A cure that only repairs what the same practice caused, or a good use in a side story with no result shown, does not by itself make the portrayal `mixed`: it stays `negative` unless the work presents a real benefit of its own (*The Fly II*, *Tekken*). For each `mixed` portrayal listed (per unit and for the whole entry in a series): `keep`, or `change` with `to` the value the rule gives, and `new_reason`, the record's two or three sentences of reason rewritten for the new value. Read the record's own reason and the judgements first: change it only when the benefit that made it `mixed` is of the kind the rule names.

**WRN, rescue harms** (warnings W6b). A harm the work presents as a rescue is not entered: genetics the heroes use against the threat (a bacterium released against invaders, a virus made to wipe out the Daleks), shown as the solution and not as a danger. For **every** warning entry of the work (the list gives them all): `keep`, or `remove` when the entry rests only on such a rescue. Entries that cite acts the judgements mark `endorsed` are flagged: look at those first, but a flag is not a verdict.

**CAR, values carried from both poles** (judgements §4). An act, relation or abstract cited on both poles of a decided MT (`answer` `pole_1` or `pole_2`) carries nothing from that entry: it is judged from the facts, as J6 and §6 say. The records listed are ones the derivation now rejects: a stored value carried from an entry that no longer carries one. For each: `judge`, with `to` the value (§6: `endorsed`, `condemned`, `contested`, `unmarked`), `reason` a line citing the facts, and `evidence_actions` the action orders it rests on; or `drop`, only when the record has `minimum_set: no` and §6 would leave it out (`not_judged`). If another entry of the work still carries a value to it, say so in `reason` and give that value.

**ORI, the trait value `origin`** (facts §5, `trait`). New value: `origin`, whether something was made, changed or is natural (a lab-made virus kept secret, the reveal that a being was engineered), only on `discover`, `reveal` and `conceal`. The actions listed are discoveries, reveals and concealments about a made or altered being or a germ whose `trait` is `identity`, `not_stated` or `none`. For each: `keep`, or `change` with `to` the new `trait` list: replace the value with `origin` when the act is about where the being or germ came from, or keep both when both are at issue (who someone is and that they were made). `identity` stays alone when the act is only about who someone is (an impostor, a hidden name).

## What you write

In `runs/codification/revision_1222/rev-03/` only:
- `verdicts.json`: a list with one item per place listed, every place answered: `{"imdb_id", "rule": "AC" | "POR" | "WRN" | "CAR" | "ORI", "where": "entry K" | "unit U" | "judgement K" | "action N" (as the list gives it), "verdict": "keep" | "remove" | "change" | "judge" | "drop", "to": "<new value, or list of values for ORI; \"\" for keep and remove>", "reason": "<one sentence; for remove, change, judge and drop, with the source's words>"}`, plus `"new_reason"` for a POR change and `"evidence_actions"` for a CAR judge. Keep verdicts may have the reason `"rule does not apply"`.
- `feedback.md`: per work, one line with your changes or "none"; the cases where a rule was hard to apply, with the passage; anything else you saw and left; minutes per work.

Then run `uv run runs/codification/revision_1222/check_verdicts.py runs/codification/revision_1222/rev-03` and fix every error it reports (it checks that every place has one valid verdict). Do not edit the coding files: the session applies your verdicts. Edit no file outside your folder. Never commit.

**Final message,** in under 150 words: per rule, the verdicts other than keep; the check's last line; the three hardest calls.
