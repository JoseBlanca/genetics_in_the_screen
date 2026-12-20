You are practitioner rechecker 1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). The practitioner codings are settled, but the curator has just clarified three rules of the sheet (now draft 5). You recheck only the values those rules touch.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (draft 5: read it in full first) and `practitioners_format.md` beside it;
2. your list, `runs/codification/practitioners_trial2/recheck_1.csv`: work, person, unit, trait and present value;
3. the settled files of the works on it, `runs/codification/practitioners_trial2/settled/<imdb_id>.practitioners.json`;
4. when a file's evidence does not settle a value, the work's `works/dossiers/<imdb_id>.enrichment.md` and `works/dossiers/<imdb_id>.md`, and for a series the episode dossiers in `works/dossiers/episodes/`.
Nothing else in `docs/`, `works/` or `runs/`. No web searches, no downloads.

**What each trait on the list asks:**
- `organisation`: does the person own or lead the organisation the work is done for, so that its goals are theirs to set? Then `heads`. Anyone who answers to someone above them (a manager, an officer, a department head, an operation's commander) keeps `aligned`, `against` or `coerced`. A lone worker with a private lab or a personal project and no organisation stays `independent`. The list is wide on purpose: most values will stay. Check changes of `organisation` too.
- `capacity`: does the person do or order genetic work in that storyline? Doing it includes researching heredity or genetic material, making, testing or treating the people or beings of the genetic intervention, and assisting in that. If they do, keep the value. If a scientist or doctor neither does nor orders any, `other`, with the profession in `doubts`; then the eight scientist-only traits become `not_applicable` and their evidence and changes are removed. Work that is only another science (physics, seismology, ordinary medicine) is not genetic work.
- `mental_state`: `sound` only when the story raises the question (someone calls the person mad, or they break down later) and their conduct shows a sound mind. Calm or calculated conduct alone is `not_shown`, with its evidence removed. A settled change to `unstable` is a later breakdown, so the `sound` before it can stay. The evidence line of a `sound` you keep must show both the question and the conduct. Items listed as `not_shown` were `sound` for one coder: apply the same rule.

Do not touch any other trait, person or work, even if you disagree with it; note it in your log instead.

**Write:**
- your corrections, directly in the files in `runs/codification/practitioners_trial2/settled/`, only the works on your list (other agents are editing the other works). Keep the JSON layout, update the evidence line of each value you change, and leave `coder` as it is;
- `runs/codification/practitioners_trial2/recheck_1/log.md`: one line per changed value (work, person, unit, trait, old, new, why), then one line per value you kept but found close, then the count of items checked;
- then run `uv run code/practitioners.py check runs/codification/practitioners_trial2/settled` and fix any error in your works.

Helper files only in `runs/codification/practitioners_trial2/recheck_1/scratch/`. Edit nothing else. Never commit.

**Final message:** under 150 words: items checked, values changed by trait, the closest calls, and anything the rules leave unclear.
