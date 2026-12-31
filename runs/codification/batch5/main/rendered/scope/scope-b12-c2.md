You are scope checker scope-b12-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, in which groups, how relevant its genetics is to the plot, and which side it takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `docs/agent_docs/scope_check.md` (your sheet: read it in full first);
2. in `docs/agent_docs/evaluate_titles.md`, only the section "Scope: groups and prominence" (from its heading to the next `##` heading);
3. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `code/enrich_context.py` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the rest of `evaluate_titles.md` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5):**
- tt1371111 — Cloud Atlas — dossier `works/dossiers/tt1371111.md`
- tt2374144 — Gintama: The Movie: The Final Chapter: Be Forever Yorozuya — dossier `works/dossiers/tt2374144.md`
- tt2790012 — The Pathos in the Pathogens — dossier `works/dossiers/tt2790012.md`
- tt1877832 — X-Men: Days of Future Past — dossier `works/dossiers/tt1877832.md`
- tt3127794 — Anselmi: The Young Werewolf — dossier `works/dossiers/tt3127794.md`

**Write**, in `runs/codification/batch5/main/scope/scope-b12-c2/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); check that each file parses;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/codification/batch5/main/scope/scope-b12-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each, and the hardest calls.
