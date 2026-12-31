You are practitioner adjudicator practitioners-b01-adj in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders described, independently, how each work below presents each person who does the work of a field that drives the story. Where they differ, you decide, following the sheet exactly. You write one settled coding per work.

**Read, and read only:**
1. `runs/shared/run_v/rules/sheets/practitioners/practitioners.md` (the sheet: read it in full first);
2. `runs/shared/run_v/rules/sheets/practitioners/practitioners_format.md` (the output format);
3. the two coders' files for each work: `runs/shared/run_v/practitioners/practitioners-b01-c1/<imdb_id>.practitioners.json` and `runs/shared/run_v/practitioners/practitioners-b01-c2/<imdb_id>.practitioners.json` (their values, evidence, changes and doubts);
4. `runs/shared/run_v/practitioners/practitioners-b01-adj/disagreements.csv`: every person, unit and trait where the two differ, with both evidence lines;
5. to settle a disagreement, the work's enrichment file and dossier (`runs/shared/run_v/dossiers/<imdb_id>.enrichment.md`, `runs/shared/run_v/dossiers/<imdb_id>.md`) and, for a series, the episode dossiers in `runs/shared/run_v/dossiers/episodes/` that the enrichment lists.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your works (5):** tt0053200 tt0074475 tt5536610 tt1621426 tt2209159

**How to settle:**
- Where the coders agree, keep their value; take the clearer of their two evidence lines. Do not reopen an agreed value unless it plainly breaks a rule of the sheet; if you do, say so in `adjudications.md`.
- Where they differ, check each evidence line against the sources and the sheet, and choose the value the evidence and the sheet support. If neither value holds, write the value that does (often `not_shown`: the ordinary value needs its own evidence, sheet P3). Never split the difference.
- A changed `capacity` decides whether the scientist-only traits apply: if you settle on a non-scientific capacity they are `not_applicable`; if on a scientific one, settle each of them too.
- `changes`: keep a change only if its evidence holds and the trait's settled value is its starting value.

**Write**, in `runs/shared/run_v/practitioners/practitioners-b01-adj/` only:
- one `<imdb_id>.practitioners.json` per work, in the format of `practitioners_format.md`, with `"coder": "practitioners-b01-adj"`; `doubts` holds your own remaining doubts;
- `adjudications.md`: one line per disagreement you settled: work, person, unit, trait, coder 1's value, coder 2's value, your value, and why in a few words;
- then run `uv run runs/shared/code/practitioners.py check runs/shared/run_v/practitioners/practitioners-b01-adj --codings runs/shared/run_v/codings` and fix every error it reports.

Helper files only in `runs/shared/run_v/practitioners/practitioners-b01-adj/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works settled, how many disagreements, how many went to coder 1, coder 2, or a third value, and any rule of the sheet you found hard to apply.
