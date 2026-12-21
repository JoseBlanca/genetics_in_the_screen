You are reviser rev_b11 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled fact coding. Since it was made, five rules of the facts sheet have changed. Bring each coding into line with them: change what the new rules require and nothing else. Do not recode the work, and leave anything else you would have coded differently as it is (note it in `feedback.md`).

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (in full first; the changed rules are marked `[new: pending N]`) and `docs/agent_docs/sheets/facts_format.md`;
2. for each work, the files listed with it: its fact coding, its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names, for the units the coding has.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` or `results/` outside the files listed and your own folder (no plot analysis, no other agent's folder). The project's instruction to read `docs/HANDOFF.md` does not apply to you. Do not search the web. Work from the files, not from memory of the works. Do the work yourself, without other agents.

**Your works (5):**
- tt0059914 Wild, Wild Planet: `runs/codification/revision_b2/input/tt0059914.facts.json`, `works/dossiers/tt0059914.md`, `works/dossiers/tt0059914.enrichment.md`
  places a script found: {"orders": {"beings": ["FA"], "harm_without_them": [2, 5, 7]}, "objections_or_defied_warnings": [4]}
- tt0119860 Parasite Eve: `runs/codification/revision_b2/input/tt0119860.facts.json`, `works/dossiers/tt0119860.md`, `works/dossiers/tt0119860.enrichment.md`
  places a script found: {"germ": {"microbes_without_create": ["MI"], "biologic_acts": [7]}, "objections_or_defied_warnings": [3]}
- tt1021759 The Many Loves of Dobie Gillis "The Fast White Mouse": `runs/codification/revision_b2/input/tt1021759.facts.json`, `works/dossiers/tt1021759.md`, `works/dossiers/tt1021759.enrichment.md`
  places a script found: {"objections_or_defied_warnings": [13]}
- tt1160699 Yasha: `runs/codification/revision_b2/input/tt1160699.facts.json`, `works/dossiers/tt1160699.md`, `works/dossiers/tt1160699.enrichment.md`
  places a script found: {"germ": {"microbes_without_create": ["VA"], "biologic_acts": [10, 25, 26, 29, 34]}, "orders": {"beings": ["RI", "SE"], "harm_without_them": [4, 5, 8, 9, 20, 22]}, "objections_or_defied_warnings": [17, 21, 32], "kinship": [2, 11, 12, 13, 14, 27, 33]}
- tt3512956 Spermicide: `runs/codification/revision_b2/input/tt3512956.facts.json`, `works/dossiers/tt3512956.md`, `works/dossiers/tt3512956.enrichment.md`
  places a script found: {"orders": {"beings": ["AN", "BR", "DO", "GK", "IS", "TY"], "harm_without_them": [9, 11]}, "kinship": [8, 14]}

The places a script found are pointers, not a verdict: most need no change, and the script can miss cases. Read each work's dossier and enrichment once with the five rules in mind.

**The rules:**
- **5, `origin: altered`** (§4.1). Beings a person's act changed in body or genome, on purpose or by accident. Altered before its first appearance → `origin: altered`. Altered during the story → `origin` stays `natural`, with a `changes` record `{"trait": "origin", "value": "altered", "after": <the altering act's order>, "because_of": [<that order>]}`. Never for a natural mutant. `engineered` is for beings designed from the start: an existing being coded `engineered` only because it was changed later becomes `altered`.
- **6, the making of a germ** (S4). A germ people made whose making the sources state, with no `create` of its own: add one. A strain people changed or "enhanced" counts as made, even when the sources only mention it inside another act (an injection, a weapon); unnamed makers are `not_stated`. If another act's `technique` or `trait` was there only for the making, leave that act as it is unless it becomes wrong.
- **7, a made or altered being that carries out harm on orders** (§5.3) is a co-agent of that act, beside whoever ordered it. Add a `works_under` relation if it is missing.
- **8, `defies: warning`** (§5.5): an objection or warning about the genetic work, made by anyone before it **or after it began, when the work then goes on**; marked on the act that continues. The warning must be about that act and against it: advice to others to stay away, a victim's resistance or cry, and a practical remark do not count. Check every work for this one, whatever the script found. If the continuation had been merged into the first act, code it as its own action.
- **9, `trait: kinship`** (§5.4): tests, deductions, disclosures or concealments of a family tie (parentage, siblings). `ancestry` is descent from a people, line or species; `identity` is who someone is. Replace the value, or keep both when both are at issue.

**Numbers never change.** Other files cite the `order` numbers. Never renumber, delete or reorder an existing action. A new action takes the next free number after the highest, goes at the end of `actions`, and has the extra field `"placed_after": <order of the existing action it follows in the story, 0 if before all>`; write all its slots as the format says.

**Record every change** in a top-level list `revision`: `{"rule": 5|6|7|8|9, "where": "participant XX" | "action N" | "relation A-B", "field": "<field, or added>", "before": "…", "after": "…", "reason": "<one sentence citing the source's words>"}` (one record per changed field; one for each added action, participant or relation).

**Write**, in `runs/codification/revision_b2/rev_b11/` only:
- one `<imdb_id>.facts.json` per work (the whole coding with your changes; a work that needs none: a copy with `"revision": []`);
- `feedback.md`: per work, one line with what you changed or "none"; the cases where a rule was hard to apply, with the passage; minutes per work.

Make the edits with a script in `runs/codification/revision_b2/rev_b11/scratch/` that loads the input and changes it, so that nothing else moves. Then run `uv run runs/codification/revision_b2/check_revision.py runs/codification/revision_b2/rev_b11` and fix every error it reports (it runs the facts validator and compares your files with the inputs). Edit no file outside your folder. Never commit.

**Final message,** in under 150 words: per work, the changes by rule; the check's last line; the three hardest calls.
