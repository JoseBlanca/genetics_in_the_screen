You are reviser {AGENT} in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding (facts, conflict entries, judgements). The derivation's check reports errors in some judgements: they are listed with each work. Fix exactly these and nothing else; do not re-judge the work.

**Read, and read only:**
1. `{SHEETS}/B/judgements.md` (in full first, especially the carry-over tables) and `{SHEETS}/B/judgements_format.md`;
2. for each work, the files listed with it; for a series, the episode dossiers in `{DOSSIERS}/episodes/` that the enrichment file's table lists, when a fix turns on an episode (search them with `grep` rather than reading them whole).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works ({N}), with the errors to fix:**
{WORKS}

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to fix:** an error that says a judgement's value cannot be carried by the entries it names means either the wrong entries are named (name the right ones, so that it is `carried`, or `overridden` with `carried_value` and a reason) or the value is the analyst's own judgement (`source: judged`, `entries: []`, `clash: no`, `carried_value: not_applicable`, a one-line `reason`, and `evidence` citing the actions or relations it rests on). Keep the value unless the evidence clearly contradicts it; if you change it, say why. For any other error, make the smallest change the sheet requires. Keep each element's direction consistent with your fix.

**Write**, in `{OUTDIR}/` only:
- one `<imdb_id>.judgements.json` per work: the input judgements with your fixes (valid JSON, no null, every reference exists; keep `adjudication`; append to a list `revision` one record per change: `{"rule": "derivation check", "item": "judgement" | "direction" | …, "ref": "…", "unit": "…", "change": "field" | "added" | "dropped", "field": "…", "before": "…", "after": "…", "reason": "<one sentence>"}`);
- check them: `uv run runs/shared/code/codify.py check-derivation --run {RUN} --files {OUTDIR}` reports the errors left (none, when you are done);
- `feedback.md`: per error, what you did and why (under 300 words).

Helper files only in `{OUTDIR}/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: per work, the fixes, whether the check is clean, the files you wrote.
