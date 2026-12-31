You are reviser rev-r1-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding (facts, conflict entries, judgements). The derivation's check reports errors in some judgements: they are listed with each work. Fix exactly these and nothing else; do not re-judge the work.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/judgements.md` (in full first, especially the carry-over tables) and `docs/agent_docs/sheets/B/judgements_format.md`;
2. for each work, the files listed with it; for a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a fix turns on an episode (search them with `grep` rather than reading them whole).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (3), with the errors to fix:**
- tt0115123 — The Burning Zone — dossier `works/dossiers/tt0115123.md`; enrichment `works/dossiers/tt0115123.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b21-c1/tt0115123.facts.json`; conflicts `runs/codification/batch5/main/conflicts/conflicts-b21-adj/tt0115123.conflicts.json`; judgements `runs/codification/batch5/main/judgements/judgements-b20-adj/tt0115123.judgements.json`
    - analyst_reading[0].value: 'not_applicable' not in ['positive', 'negative', 'mixed', 'neutral']
    - settled storylines: none; the series is coded as anthology (facts sheet §2)
- tt2215797 — Zero Hour — dossier `works/dossiers/tt2215797.md`; enrichment `works/dossiers/tt2215797.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b27-c1/tt2215797.facts.json`; conflicts `runs/codification/batch5/main/conflicts/conflicts-b27-adj/tt2215797.conflicts.json`; judgements `runs/codification/batch5/main/judgements/judgements-b26-adj/tt2215797.judgements.json`
    - judgements[50] (participant KM): a named entry carries nothing to participant KM by the table
    - judgements[51] (participant ID3): a named entry carries nothing to participant ID3 by the table
    - settled storylines: the whole series is one storyline (units: [])
- tt3823912 — Team Hot Wheels: The Origin of Awesome! — dossier `works/dossiers/tt3823912.md`; enrichment `works/dossiers/tt3823912.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3823912.facts.json`; conflicts `runs/codification/batch5/main/conflicts/conflicts-b13-adj/tt3823912.conflicts.json`; judgements `runs/codification/batch5/main/judgements/judgements-b12-adj/tt3823912.judgements.json`
    - minimum set: participant JE (protagonist/antagonist) not judged in unit not_applicable
    - minimum set: action 6 (a protagonist's or antagonist's harming act) not judged in unit not_applicable

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to fix:** an error that says a judgement's value cannot be carried by the entries it names means either the wrong entries are named (name the right ones, so that it is `carried`, or `overridden` with `carried_value` and a reason) or the value is the analyst's own judgement (`source: judged`, `entries: []`, `clash: no`, `carried_value: not_applicable`, a one-line `reason`, and `evidence` citing the actions or relations it rests on). Keep the value unless the evidence clearly contradicts it; if you change it, say why. For any other error, make the smallest change the sheet requires. Keep each element's direction consistent with your fix.

**Write**, in `runs/codification/batch5/main/revise/rev-r1-b01/` only:
- one `<imdb_id>.judgements.json` per work: the input judgements with your fixes (valid JSON, no null, every reference exists; keep `adjudication`; append to a list `revision` one record per change: `{"rule": "derivation check", "item": "judgement" | "direction" | …, "ref": "…", "unit": "…", "change": "field" | "added" | "dropped", "field": "…", "before": "…", "after": "…", "reason": "<one sentence>"}`);
- check them: `uv run code/codify.py check-derivation --run runs/codification/batch5/main --files runs/codification/batch5/main/revise/rev-r1-b01` reports the errors left (none, when you are done);
- `feedback.md`: per error, what you did and why (under 300 words).

Helper files only in `runs/codification/batch5/main/revise/rev-r1-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: per work, the fixes, whether the check is clean, the files you wrote.
