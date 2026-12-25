You are practitioner adjudicator practitioners-b15-adj in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders described, independently, how each work below presents each person who does genetic work. Where they differ, you decide, following the sheet exactly. You write one settled coding per work.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (the sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (the output format);
3. the two coders' files for each work: `runs/codification/batch6/main/practitioners/practitioners-b15-c1/<imdb_id>.practitioners.json` and `runs/codification/batch6/main/practitioners/practitioners-b15-c2/<imdb_id>.practitioners.json` (their values, evidence, changes and doubts);
4. `runs/codification/batch6/main/practitioners/practitioners-b15-adj/disagreements.csv`: every person, unit and trait where the two differ, with both evidence lines;
5. to settle a disagreement, the work's enrichment file and dossier (`works/dossiers/<imdb_id>.enrichment.md`, `works/dossiers/<imdb_id>.md`) and, for a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment lists.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your works (5):** tt14821144 tt18413900 tt14636186 tt14759062 tt13654226

**How to settle:**
- Where the coders agree, keep their value; take the clearer of their two evidence lines. Do not reopen an agreed value unless it plainly breaks a rule of the sheet; if you do, say so in `adjudications.md`.
- Where they differ, check each evidence line against the sources and the sheet, and choose the value the evidence and the sheet support. If neither value holds, write the value that does (often `not_shown`: the ordinary value needs its own evidence, sheet P3). Never split the difference.
- A changed `capacity` decides whether the scientist-only traits apply: if you settle on a non-scientific capacity they are `not_applicable`; if on a scientific one, settle each of them too.
- `changes`: keep a change only if its evidence holds and the trait's settled value is its starting value.

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b15-adj/` only:
- one `<imdb_id>.practitioners.json` per work, in the format of `practitioners_format.md`, with `"coder": "practitioners-b15-adj"`; `doubts` holds your own remaining doubts;
- `adjudications.md`: one line per disagreement you settled: work, person, unit, trait, coder 1's value, coder 2's value, your value, and why in a few words;
- then run `uv run code/practitioners.py check runs/codification/batch6/main/practitioners/practitioners-b15-adj --codings runs/codification/batch6/main/codings` and fix every error it reports.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b15-adj/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works settled, how many disagreements, how many went to coder 1, coder 2, or a third value, and any rule of the sheet you found hard to apply.
