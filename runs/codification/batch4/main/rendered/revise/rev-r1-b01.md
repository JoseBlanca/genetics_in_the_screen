You are reviser rev-r1-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding (facts, conflict entries, judgements). The derivation's check reports errors in some judgements: they are listed with each work. Fix exactly these and nothing else; do not re-judge the work.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/judgements.md` (in full first, especially the carry-over tables) and `docs/agent_docs/sheets/B/judgements_format.md`;
2. for each work, the files listed with it; for a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a fix turns on an episode (search them with `grep` rather than reading them whole).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (5), with the errors to fix:**
- tt0070222 — Invasion of the Bee Girls — dossier `works/dossiers/tt0070222.md`; enrichment `works/dossiers/tt0070222.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b02-c1/tt0070222.facts.json`; conflicts `runs/codification/batch4/main/conflicts/conflicts-b02-adj/tt0070222.conflicts.json`; judgements `runs/codification/batch4/main/judgements/judgements-b02-adj/tt0070222.judgements.json`
    - judgements[12] (participant IM): a named entry carries nothing to participant IM by the table
- tt0146233 — Repligator — dossier `works/dossiers/tt0146233.md`; enrichment `works/dossiers/tt0146233.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b07-c1/tt0146233.facts.json`; conflicts `runs/codification/batch4/main/conflicts/conflicts-b07-adj/tt0146233.conflicts.json`; judgements `runs/codification/batch4/main/judgements/judgements-b07-adj/tt0146233.judgements.json`
    - minimum set: participant SO (protagonist/antagonist) not judged in unit not_applicable
- tt15797200 — Natural Order — dossier `works/dossiers/tt15797200.md`; enrichment `works/dossiers/tt15797200.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b16-c1/tt15797200.facts.json`; conflicts `runs/codification/batch4/main/conflicts/conflicts-b16-adj/tt15797200.conflicts.json`; judgements `runs/codification/batch4/main/judgements/judgements-b16-adj/tt15797200.judgements.json`
    - judgements[9] (participant ID): a named entry carries nothing to participant ID by the table
- tt1663662 — Pacific Rim — dossier `works/dossiers/tt1663662.md`; enrichment `works/dossiers/tt1663662.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b12-c1/tt1663662.facts.json`; conflicts `runs/codification/batch4/main/conflicts/conflicts-b12-adj/tt1663662.conflicts.json`; judgements `runs/codification/batch4/main/judgements/judgements-b12-adj/tt1663662.judgements.json`
    - judgements[15] (participant KO): a named entry carries nothing to participant KO by the table
- tt31173249 — Z-Mom — dossier `works/dossiers/tt31173249.md`; enrichment `works/dossiers/tt31173249.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b17-c1/tt31173249.facts.json`; conflicts `runs/codification/batch4/main/conflicts/conflicts-b17-adj/tt31173249.conflicts.json`; judgements `runs/codification/batch4/main/judgements/judgements-b17-adj/tt31173249.judgements.json`
    - analyst_reading[0].value: 'not_applicable' not in ['positive', 'negative', 'mixed', 'neutral']

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to fix:** an error that says a judgement's value cannot be carried by the entries it names means either the wrong entries are named (name the right ones, so that it is `carried`, or `overridden` with `carried_value` and a reason) or the value is the analyst's own judgement (`source: judged`, `entries: []`, `clash: no`, `carried_value: not_applicable`, a one-line `reason`, and `evidence` citing the actions or relations it rests on). Keep the value unless the evidence clearly contradicts it; if you change it, say why. For any other error, make the smallest change the sheet requires. Keep each element's direction consistent with your fix.

**Write**, in `runs/codification/batch4/main/revise/rev-r1-b01/` only:
- one `<imdb_id>.judgements.json` per work: the input judgements with your fixes (valid JSON, no null, every reference exists; keep `adjudication`; append to a list `revision` one record per change: `{"rule": "derivation check", "item": "judgement" | "direction" | …, "ref": "…", "unit": "…", "change": "field" | "added" | "dropped", "field": "…", "before": "…", "after": "…", "reason": "<one sentence>"}`);
- check them: `uv run code/codify.py check-derivation --run runs/codification/batch4/main --files runs/codification/batch4/main/revise/rev-r1-b01` reports the errors left (none, when you are done);
- `feedback.md`: per error, what you did and why (under 300 words).

Helper files only in `runs/codification/batch4/main/revise/rev-r1-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: per work, the fixes, whether the check is clean, the files you wrote.
