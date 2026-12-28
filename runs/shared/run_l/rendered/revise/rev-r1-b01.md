You are reviser rev-r1-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding (facts, conflict entries, judgements). The derivation's check reports errors in some judgements: they are listed with each work. Fix exactly these and nothing else; do not re-judge the work.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (in full first, especially the carry-over tables) and `runs/shared/sheets/B/judgements_format.md`;
2. for each work, the files listed with it; for a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a fix turns on an episode (search them with `grep` rather than reading them whole).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (2), with the errors to fix:**
- tt2128312 — The River "The Experiment" — dossier `runs/shared/run_l/dossiers/tt2128312.md`; enrichment `runs/shared/run_l/dossiers/tt2128312.enrichment.md`; facts `runs/shared/run_l/facts/facts-b10-c1/tt2128312.facts.json`; conflicts `runs/shared/run_l/conflicts/conflicts-b10-adj/tt2128312.conflicts.json`; judgements `runs/shared/run_l/judgements/judgements-b10-adj/tt2128312.judgements.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (mention), medical_research (central), nature_study (mention)
    - minimum set: action 6 (a protagonist's or antagonist's harming act) not judged in unit not_applicable
- tt3155320 — Extant — dossier `runs/shared/run_l/dossiers/tt3155320.md`; enrichment `runs/shared/run_l/dossiers/tt3155320.enrichment.md`; facts `runs/shared/run_l/facts/facts-b32-c1/tt3155320.facts.json`; conflicts `runs/shared/run_l/conflicts/conflicts-b32-adj/tt3155320.conflicts.json`; judgements `runs/shared/run_l/judgements/judgements-b32-adj/tt3155320.judgements.json`
    - fields: genetic (central), reproductive (relevant), medical (relevant), medical_research (relevant), psychiatric (relevant), psychological (mention), mind_not_stated (mention), nature_study (mention)
    - scientists[14].presented: None not in ['endorsed', 'condemned', 'contested', 'unmarked']
    - scientists[15]: NM twice in one unit (one record, with all its fields; only medical and medical_research may be in two records, with no field in both)
    - scientists[16]: NM twice in one unit (one record, with all its fields; only medical and medical_research may be in two records, with no field in both)
    - scientists[17].presented: None not in ['endorsed', 'condemned', 'contested', 'unmarked']
    - scientists[18]: SH twice in one unit (one record, with all its fields; only medical and medical_research may be in two records, with no field in both)
    - scientists[19]: SH twice in one unit (one record, with all its fields; only medical and medical_research may be in two records, with no field in both)
    - scientists[20].presented: None not in ['endorsed', 'condemned', 'contested', 'unmarked']
    - scientists[21]: GS twice in one unit (one record, with all its fields; only medical and medical_research may be in two records, with no field in both)
    - scientists[22]: GS twice in one unit (one record, with all its fields; only medical and medical_research may be in two records, with no field in both)
    - settled storylines: the whole series is one storyline (units: [])

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to fix:** an error that says a judgement's value cannot be carried by the entries it names means either the wrong entries are named (name the right ones, so that it is `carried`, or `overridden` with `carried_value` and a reason) or the value is the analyst's own judgement (`source: judged`, `entries: []`, `clash: no`, `carried_value: not_applicable`, a one-line `reason`, and `evidence` citing the actions or relations it rests on). Keep the value unless the evidence clearly contradicts it; if you change it, say why. For any other error, make the smallest change the sheet requires. Keep each element's direction consistent with your fix.

**Write**, in `runs/shared/run_l/revise/rev-r1-b01/` only:
- one `<imdb_id>.judgements.json` per work: the input judgements with your fixes (valid JSON, no null, every reference exists; keep `adjudication`; append to a list `revision` one record per change: `{"rule": "derivation check", "item": "judgement" | "direction" | …, "ref": "…", "unit": "…", "change": "field" | "added" | "dropped", "field": "…", "before": "…", "after": "…", "reason": "<one sentence>"}`);
- check them: `uv run runs/shared/code/codify.py check-derivation --run runs/shared/run_l --files runs/shared/run_l/revise/rev-r1-b01` reports the errors left (none, when you are done);
- `feedback.md`: per error, what you did and why (under 300 words).

Helper files only in `runs/shared/run_l/revise/rev-r1-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: per work, the fixes, whether the check is clean, the files you wrote.
