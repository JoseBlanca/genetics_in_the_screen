You are reviser rev-r1-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding (facts, conflict entries, judgements). The derivation's check reports errors in some judgements: they are listed with each work. Fix exactly these and nothing else; do not re-judge the work.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (in full first, especially the carry-over tables) and `runs/shared/sheets/B/judgements_format.md`;
2. for each work, the files listed with it; for a series, the episode dossiers in `runs/shared/run_k/dossiers/episodes/` that the enrichment file's table lists, when a fix turns on an episode (search them with `grep` rather than reading them whole).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (2), with the errors to fix:**
- tt0227379 — Rex: A Dinosaur's Story — dossier `runs/shared/run_k/dossiers/tt0227379.md`; enrichment `runs/shared/run_k/dossiers/tt0227379.enrichment.md`; facts `runs/shared/run_k/facts/facts-b07-c1/tt0227379.facts.json`; conflicts `runs/shared/run_k/conflicts/conflicts-b07-adj/tt0227379.conflicts.json`; judgements `runs/shared/run_k/judgements/judgements-b07-adj/tt0227379.judgements.json`
    - fields: genetic (central), veterinary (mention), nature_study (relevant)
    - minimum set: action 11 (a protagonist's or antagonist's harming act) not judged in unit not_applicable
- tt6348138 — Missing Link — dossier `runs/shared/run_k/dossiers/tt6348138.md`; enrichment `runs/shared/run_k/dossiers/tt6348138.enrichment.md`; facts `runs/shared/run_k/facts/facts-b19-c1/tt6348138.facts.json`; conflicts `runs/shared/run_k/conflicts/conflicts-b19-adj/tt6348138.conflicts.json`; judgements `runs/shared/run_k/judgements/judgements-b19-adj/tt6348138.judgements.json`
    - fields: medical (mention), nature_study (central)
    - judgements[0] (participant LF): entries of the unit carry different values ['condemned', 'contested'] (MT-C1, MT-A2, MV-welfare): a clash, should be judged

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to fix:** an error that says a judgement's value cannot be carried by the entries it names means either the wrong entries are named (name the right ones, so that it is `carried`, or `overridden` with `carried_value` and a reason) or the value is the analyst's own judgement (`source: judged`, `entries: []`, `clash: no`, `carried_value: not_applicable`, a one-line `reason`, and `evidence` citing the actions or relations it rests on). Keep the value unless the evidence clearly contradicts it; if you change it, say why. For any other error, make the smallest change the sheet requires. Keep each element's direction consistent with your fix.

**Write**, in `runs/shared/run_k/revise/rev-r1-b01/` only:
- one `<imdb_id>.judgements.json` per work: the input judgements with your fixes (valid JSON, no null, every reference exists; keep `adjudication`; append to a list `revision` one record per change: `{"rule": "derivation check", "item": "judgement" | "direction" | …, "ref": "…", "unit": "…", "change": "field" | "added" | "dropped", "field": "…", "before": "…", "after": "…", "reason": "<one sentence>"}`);
- check them: `uv run runs/shared/code/codify.py check-derivation --run runs/shared/run_k --files runs/shared/run_k/revise/rev-r1-b01` reports the errors left (none, when you are done);
- `feedback.md`: per error, what you did and why (under 300 words).

Helper files only in `runs/shared/run_k/revise/rev-r1-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: per work, the fixes, whether the check is clean, the files you wrote.
