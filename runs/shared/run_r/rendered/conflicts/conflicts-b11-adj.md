You are conflicts adjudicator conflicts-b11-adj in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two analysts have independently coded, with the same sheet, the conflicts each work below stages. Your task is to produce, for each work, the single coding that will be the measurement: keep what they agree on, and decide each disagreement from the evidence, with a reason. Judge; do not analyse a third time.

**Read, and read only:**
1. `runs/shared/sheets/B/conflicts.md` (the analysts' sheet: read it in full first), its format `runs/shared/sheets/B/conflicts_format.md`, and its appendices `runs/shared/sheets/B/conflicts_appendix_*.md` when you need one;
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), the fact coding, and the two analysts' conflict codings. For a series, the episode dossiers in `runs/shared/run_r/dossiers/episodes/` that the enrichment file's table lists, when a disagreement turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0684908 — Steeling the Show — dossier `runs/shared/run_r/dossiers/tt0684908.md`; enrichment `runs/shared/run_r/dossiers/tt0684908.enrichment.md`; facts `runs/shared/run_r/facts/facts-b11-c1/tt0684908.facts.json`; conflicts analyst 1 `runs/shared/run_r/conflicts/conflicts-b11-c1/tt0684908.conflicts.json`; conflicts analyst 2 `runs/shared/run_r/conflicts/conflicts-b11-c2/tt0684908.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (relevant)
- tt0747915 — The Violet Hour — dossier `runs/shared/run_r/dossiers/tt0747915.md`; enrichment `runs/shared/run_r/dossiers/tt0747915.enrichment.md`; facts `runs/shared/run_r/facts/facts-b11-c1/tt0747915.facts.json`; conflicts analyst 1 `runs/shared/run_r/conflicts/conflicts-b11-c1/tt0747915.conflicts.json`; conflicts analyst 2 `runs/shared/run_r/conflicts/conflicts-b11-c2/tt0747915.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (relevant)
- tt0780606 — Shock to the System — dossier `runs/shared/run_r/dossiers/tt0780606.md`; enrichment `runs/shared/run_r/dossiers/tt0780606.enrichment.md`; facts `runs/shared/run_r/facts/facts-b11-c1/tt0780606.facts.json`; conflicts analyst 1 `runs/shared/run_r/conflicts/conflicts-b11-c1/tt0780606.conflicts.json`; conflicts analyst 2 `runs/shared/run_r/conflicts/conflicts-b11-c2/tt0780606.conflicts.json`
    - fields: psychiatric (central)
- tt0855822 — Huddersfield — dossier `runs/shared/run_r/dossiers/tt0855822.md`; enrichment `runs/shared/run_r/dossiers/tt0855822.enrichment.md`; facts `runs/shared/run_r/facts/facts-b11-c1/tt0855822.facts.json`; conflicts analyst 1 `runs/shared/run_r/conflicts/conflicts-b11-c1/tt0855822.conflicts.json`; conflicts analyst 2 `runs/shared/run_r/conflicts/conflicts-b11-c2/tt0855822.conflicts.json`
    - fields: medical (mention), psychiatric (relevant), mind_not_stated (mention)
- tt0896815 — Missing — dossier `runs/shared/run_r/dossiers/tt0896815.md`; enrichment `runs/shared/run_r/dossiers/tt0896815.enrichment.md`; facts `runs/shared/run_r/facts/facts-b11-c1/tt0896815.facts.json`; conflicts analyst 1 `runs/shared/run_r/conflicts/conflicts-b11-c1/tt0896815.conflicts.json`; conflicts analyst 2 `runs/shared/run_r/conflicts/conflicts-b11-c2/tt0896815.conflicts.json`
    - fields: genetic (mention), medical (mention), psychiatric (central)

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to decide, for each work:**
- An entry both analysts record (same code and the same conflict, perhaps labelled differently) is kept. Where they differ on a field (centrality, poles, `whose`, answer, `borne_out`, mode, violator, victims, acts), decide from the evidence by the sheet's rules.
- An entry only one analyst records: first check whether the other recorded the same conflict under another code (then it is a disagreement on the code: choose the one the sheet's key and tests support). Otherwise keep it only if it passes the sheet's thresholds on the evidence; else drop it.
- You may add an entry neither analyst found only if the evidence plainly stages it and it passes the thresholds; mark it `missed`. Rarely.
- Do not split the difference: choose, and say why in one sentence that cites the dossier, the enrichment or the fact coding.

**Write**, in `runs/shared/run_r/conflicts/conflicts-b11-adj/` only:
- one `<imdb_id>.conflicts.json` per work, in the format of `conflicts_format.md` (valid JSON, no null, every reference one that exists in the fact coding), with one more top-level list, `adjudication`: one record per disagreement settled, `{"code": "…", "conflict": "…", "issue": "presence" · "code" · "centrality" · "poles" · "answer" · "outcome" · "borne_out" · "mode" · "participants" · "claimed_good" · "vice" · "acts" · "cited" · "framing_disputed" · "situation" · "other" · "evidence" · "missed", "analyst_1": "<what it coded>", "analyst_2": "<what it coded>", "decision": "…", "reason": "…"}`; agreements are not listed; `[]` when they agree on everything. Differences only in which action numbers, relations or ideas an entry lists (`acts`, `evidence.actions`, the citations) are merged by the sheet's citation minimum without a record (curator, 2026-12-22). Check that each file parses and every reference exists. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_r --stage conflicts --agent conflicts-b11-adj` and fix every error it reports, until it reports none (do not open its source).
- `feedback.md`: the disagreements that recur, what in the sheet causes them (rule numbers), and the sheet changes that would prevent them (under 600 words); minutes per work.

Helper files only in `runs/shared/run_r/conflicts/conflicts-b11-adj/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 250 words: how many disagreements of each kind, the recurring causes, and the files you wrote.
