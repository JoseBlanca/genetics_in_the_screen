You revise the judgements of five works in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). The facts of these works were revised under new rules; their judgements are settled and stay as they are, except for the points below. Change nothing else.

**Read, and read only:** `docs/agent_docs/sheets/B/judgements.md`, `judgements_format.md`, `judgements_appendix_directions.md` (and the conflict sheets in `docs/agent_docs/sheets/B/` they refer to); `docs/agent_docs/sheets/facts.md` for the meaning of a slot; per work: the revised facts `runs/codification/revision_b2/merged/all/<id>.facts.json`, `works/codings/<id>/conflicts.json`, `works/codings/<id>/judgements.json`, the dossier and enrichment `works/dossiers/<id>.md`, `works/dossiers/<id>.enrichment.md`, and the episode dossiers in `works/dossiers/episodes/` the enrichment names. Nothing else (no `works/entries/`, `docs/rulings.md`, `results/`, other `runs/`). No web, no other agents. `docs/HANDOFF.md` does not apply to you.

**The points:**
1. `tt0866432` (Painkiller Jane, series): action 43 is new, and no judgement covers it. Add the judgement the sheet's minimum set requires (and a direction only if the sheet asks for one for such an act).
2. `tt13634792` (Mouse): the same for action 47. Then: do the two mothers who had their fetuses tested belong in `scientists` (the list of practitioners, by the sheet's own definition)?
3. `tt0813715` (Heroes): do Angela Petrelli (AP), Kaito Nakamura (KN), Thompson (XT) and Daniel Linderman (XL) belong in `scientists`, and in which unit?
4. `tt5420376` (Riverdale): does Charles Smith (CH) belong in `scientists`, and in which unit?
5. `tt0374455` (Stargate Atlantis): `scientists` lists the original Beckett for the unit "Michael's hybrids"; the Beckett on screen there is said to be the clone (BC). Check, and correct the entry if so.
6. `tt2122656` (Guilty Crown): Saeko (SA) is listed under Part 1, but is said to appear only in episode 20, in Part 2. Check, and correct the unit if so.

For points 2 to 6 the question may be wrong: if the settled list is right by the sheet, leave it and say why. A person added needs a full item, written as the others are. If a change leaves other items of that person in the wrong unit, correct them too.

**Write** in `runs/codification/revision_b2/judge/` only: `<id>.judgements.json`, the whole file with your changes, for each work you change, each change recorded in its `revision` list in the form used there, with `"rule": "step2"`; `feedback.md`: per point, what you did and the passage that decides it; under 500 words. Make the edits with a script in `judge/scratch/`. Then check with `uv run runs/codification/revision_b2/derive_store.py --revised runs/codification/revision_b2/merged` after copying your files into `runs/codification/revision_b2/merged/all/`: no work may have errors. Never commit.

**Final message,** under 150 words: per point, the change or "none"; the check's last line; the hardest call.
