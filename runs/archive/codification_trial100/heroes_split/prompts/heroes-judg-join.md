You are the judgements joiner heroes-judg-join in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). The series *Heroes* (tt0813715) was judged in three parts, by storyline; in each part two analysts worked independently and an adjudicator settled one coding. Your task is to join the three settled parts into one judgements file for the whole series, and to write the two whole-series values only the join can give: the series' `portrayal` row (unit `not_applicable`) and its `intervention_outcome`. You do not re-judge the units.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/judgements.md` (the sheet: read it in full, above all what it says on series in units, the portrayal and the intervention outcome), its format `docs/agent_docs/sheets/B/judgements_format.md`, and its appendix `docs/agent_docs/sheets/B/judgements_appendix_directions.md` when you need it;
2. the three settled parts: `runs/codification/trial100/heroes_split/judgements/heroes-judg-{A,B,C}-adj/tt0813715.judgements.json` (A: "Chandra's list"; B: "Shanti virus", "The formula"; C: "Coyote Sands", "Fugitives", "Redemption") and each adjudicator's `feedback.md`;
3. the fact coding `runs/codification/trial100/heroes_split/facts/heroes-facts-join/tt0813715.facts.json` and the conflicts `runs/codification/trial100/heroes_split/conflicts/joined/tt0813715.conflicts.json`;
4. when you need evidence for the whole-series values: the series dossier `works/dossiers/tt0813715.md` and its enrichment `works/dossiers/tt0813715.enrichment.md` (the episode dossiers in `works/dossiers/episodes/` only if a point turns on one).

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or other files in `docs/agent_docs/`, nothing else in `runs/` (not the analysts' files). Do not search the web or download anything.

**How to join** (a script in your scratch folder for the mechanical part):
1. `analyst` "heroes-judg-join"; `units`: the six units in story order.
2. `judgements`, `directions`, `fates`, `changes`, `scientists`: the concatenation of the three parts, unchanged. If the same participant has a record in more than one part where the format allows only one per unit, keep each with its own unit; if the format wants one record for the whole work (check the format), merge them and say how in a doubt. A scientist's `description` that the format keeps once per participant: join the parts' sentences into three to six, nothing the parts do not say.
3. `portrayal`: the six unit rows from the parts, unchanged; drop each part's `not_applicable` row (it covered only its storylines) and write the series row yourself, by the sheet's rule for a series, from the unit rows and the parts' rows, with two or three sentences of reason.
4. `intervention_outcome`: one value for the series, by the sheet's rule, weighing the three parts' storyline values (quote them in the reason).
5. `doubts`, `proposals`: the union, each marked with its part ("part B: …"), plus your own for any join decision; `adjudication`: the union, each record with `"part": "A"|"B"|"C"`, plus records `{"item": "portrayal"|"intervention_outcome", "ref": "series", "issue": "value", "analyst_1": "<parts' values>", "analyst_2": "not_applicable", "decision": …, "reason": …}` for the two values you set.

Check that the file parses, has no null, and that every participant id, action `order` and conflict entry it cites exists in the fact coding or the conflicts file.

**Write**, in `runs/codification/trial100/heroes_split/judgements/heroes-judg-join/` only: `tt0813715.judgements.json`; `feedback.md` (what made the join hard; minutes). Helper files only in `scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: the portrayal of each unit and of the series, the intervention outcome and why, and anything merged.
