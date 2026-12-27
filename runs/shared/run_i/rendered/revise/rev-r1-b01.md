You are reviser rev-r1-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding (facts, conflict entries, judgements). The derivation's check reports errors in some judgements: they are listed with each work. Fix exactly these and nothing else; do not re-judge the work.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (in full first, especially the carry-over tables) and `runs/shared/sheets/B/judgements_format.md`;
2. for each work, the files listed with it; for a series, the episode dossiers in `runs/shared/run_i/dossiers/episodes/` that the enrichment file's table lists, when a fix turns on an episode (search them with `grep` rather than reading them whole).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), with the errors to fix:**
- tt0079339 — The Incredible Journey of Doctor Meg Laurel — dossier `runs/shared/run_i/dossiers/tt0079339.md`; enrichment `runs/shared/run_i/dossiers/tt0079339.enrichment.md`; facts `runs/shared/run_i/facts/facts-b03-c1/tt0079339.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b03-adj/tt0079339.conflicts.json`; judgements `runs/shared/run_i/judgements/judgements-b03-adj/tt0079339.judgements.json`
    - fields: medical (central), medical_research (mention)
    - judgements[22] (participant ID): a named entry carries nothing to participant ID by the table
    - judgements[23] (relation GA member_of VI): a named entry carries nothing to relation GA member_of VI by the table
- tt0101937 — Gawin — dossier `runs/shared/run_i/dossiers/tt0101937.md`; enrichment `runs/shared/run_i/dossiers/tt0101937.enrichment.md`; facts `runs/shared/run_i/facts/facts-b05-c1/tt0101937.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b05-adj/tt0101937.conflicts.json`; judgements `runs/shared/run_i/judgements/judgements-b05-adj/tt0101937.judgements.json`
    - fields: medical (relevant), veterinary (mention)
    - judgements[3] (participant ID): a named entry carries nothing to participant ID by the table
    - judgements[7] (participant PH): a named entry carries nothing to participant PH by the table
- tt0133162 — Some Birds Can't Fly — dossier `runs/shared/run_i/dossiers/tt0133162.md`; enrichment `runs/shared/run_i/dossiers/tt0133162.enrichment.md`; facts `runs/shared/run_i/facts/facts-b06-c1/tt0133162.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b06-adj/tt0133162.conflicts.json`; judgements `runs/shared/run_i/judgements/judgements-b06-adj/tt0133162.judgements.json`
    - fields: medical (central), veterinary (mention)
    - judgements[11] (participant ID): a named entry carries nothing to participant ID by the table
- tt0275501 — The Mark of Satan — dossier `runs/shared/run_i/dossiers/tt0275501.md`; enrichment `runs/shared/run_i/dossiers/tt0275501.enrichment.md`; facts `runs/shared/run_i/facts/facts-b07-c1/tt0275501.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b07-adj/tt0275501.conflicts.json`; judgements `runs/shared/run_i/judgements/judgements-b07-adj/tt0275501.judgements.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (relevant), medical_research (mention), psychiatric (relevant)
    - judgements[5] (participant IP): a named entry carries nothing to participant IP by the table
    - judgements[6] (participant IE): a named entry carries nothing to participant IE by the table
- tt1560356 — Episode #1.2 — dossier `runs/shared/run_i/dossiers/tt1560356.md`; enrichment `runs/shared/run_i/dossiers/tt1560356.enrichment.md`; facts `runs/shared/run_i/facts/facts-b14-c1/tt1560356.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b14-adj/tt1560356.conflicts.json`; judgements `runs/shared/run_i/judgements/judgements-b14-adj/tt1560356.judgements.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
    - judgements[7] (participant KL): a named entry carries nothing to participant KL by the table
    - judgements[8] (participant ID): a named entry carries nothing to participant ID by the table

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to fix:** an error that says a judgement's value cannot be carried by the entries it names means either the wrong entries are named (name the right ones, so that it is `carried`, or `overridden` with `carried_value` and a reason) or the value is the analyst's own judgement (`source: judged`, `entries: []`, `clash: no`, `carried_value: not_applicable`, a one-line `reason`, and `evidence` citing the actions or relations it rests on). Keep the value unless the evidence clearly contradicts it; if you change it, say why. For any other error, make the smallest change the sheet requires. Keep each element's direction consistent with your fix.

**Write**, in `runs/shared/run_i/revise/rev-r1-b01/` only:
- one `<imdb_id>.judgements.json` per work: the input judgements with your fixes (valid JSON, no null, every reference exists; keep `adjudication`; append to a list `revision` one record per change: `{"rule": "derivation check", "item": "judgement" | "direction" | …, "ref": "…", "unit": "…", "change": "field" | "added" | "dropped", "field": "…", "before": "…", "after": "…", "reason": "<one sentence>"}`);
- check them: `uv run runs/shared/code/codify.py check-derivation --run runs/shared/run_i --files runs/shared/run_i/revise/rev-r1-b01` reports the errors left (none, when you are done);
- `feedback.md`: per error, what you did and why (under 300 words).

Helper files only in `runs/shared/run_i/revise/rev-r1-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: per work, the fixes, whether the check is clean, the files you wrote.
