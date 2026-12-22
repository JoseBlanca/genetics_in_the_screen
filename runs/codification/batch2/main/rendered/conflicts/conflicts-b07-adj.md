You are conflicts adjudicator conflicts-b07-adj in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two analysts have independently coded, with the same sheet, the conflicts each work below stages. Your task is to produce, for each work, the single coding that will be the measurement: keep what they agree on, and decide each disagreement from the evidence, with a reason. Judge; do not analyse a third time.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (the analysts' sheet: read it in full first), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when you need one;
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), the fact coding, and the two analysts' conflict codings. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a disagreement turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (5):**
- tt0708634 — Star Trek: Deep Space Nine "The Quickening" — dossier `works/dossiers/tt0708634.md`; enrichment `works/dossiers/tt0708634.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0708634.facts.json`; conflicts analyst 1 `runs/codification/batch2/main/conflicts/conflicts-b07-c1/tt0708634.conflicts.json`; conflicts analyst 2 `runs/codification/batch2/main/conflicts/conflicts-b07-c2/tt0708634.conflicts.json`
- tt0119961 — Body Armor — dossier `works/dossiers/tt0119961.md`; enrichment `works/dossiers/tt0119961.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0119961.facts.json`; conflicts analyst 1 `runs/codification/batch2/main/conflicts/conflicts-b07-c1/tt0119961.conflicts.json`; conflicts analyst 2 `runs/codification/batch2/main/conflicts/conflicts-b07-c2/tt0119961.conflicts.json`
- tt0272880 — Tekken: The Motion Picture — dossier `works/dossiers/tt0272880.md`; enrichment `works/dossiers/tt0272880.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0272880.facts.json`; conflicts analyst 1 `runs/codification/batch2/main/conflicts/conflicts-b07-c1/tt0272880.conflicts.json`; conflicts analyst 2 `runs/codification/batch2/main/conflicts/conflicts-b07-c2/tt0272880.conflicts.json`
- tt0631314 — Lexx "Love Grows" — dossier `works/dossiers/tt0631314.md`; enrichment `works/dossiers/tt0631314.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0631314.facts.json`; conflicts analyst 1 `runs/codification/batch2/main/conflicts/conflicts-b07-c1/tt0631314.conflicts.json`; conflicts analyst 2 `runs/codification/batch2/main/conflicts/conflicts-b07-c2/tt0631314.conflicts.json`
- tt0218080 — Agent Red — dossier `works/dossiers/tt0218080.md`; enrichment `works/dossiers/tt0218080.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0218080.facts.json`; conflicts analyst 1 `runs/codification/batch2/main/conflicts/conflicts-b07-c1/tt0218080.conflicts.json`; conflicts analyst 2 `runs/codification/batch2/main/conflicts/conflicts-b07-c2/tt0218080.conflicts.json`

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to decide, for each work:**
- An entry both analysts record (same code and the same conflict, perhaps labelled differently) is kept. Where they differ on a field (centrality, poles, `whose`, answer, `borne_out`, mode, violator, victims, acts), decide from the evidence by the sheet's rules.
- An entry only one analyst records: first check whether the other recorded the same conflict under another code (then it is a disagreement on the code: choose the one the sheet's key and tests support). Otherwise keep it only if it passes the sheet's thresholds on the evidence; else drop it.
- You may add an entry neither analyst found only if the evidence plainly stages it and it passes the thresholds; mark it `missed`. Rarely.
- Do not split the difference: choose, and say why in one sentence that cites the dossier, the enrichment or the fact coding.

**Write**, in `runs/codification/batch2/main/conflicts/conflicts-b07-adj/` only:
- one `<imdb_id>.conflicts.json` per work, in the format of `conflicts_format.md` (valid JSON, no null, every reference one that exists in the fact coding), with one more top-level list, `adjudication`: one record per disagreement settled, `{"code": "…", "conflict": "…", "issue": "presence" · "code" · "centrality" · "poles" · "answer" · "outcome" · "borne_out" · "mode" · "participants" · "claimed_good" · "vice" · "acts" · "cited" · "framing_disputed" · "situation" · "other" · "evidence" · "missed", "analyst_1": "<what it coded>", "analyst_2": "<what it coded>", "decision": "…", "reason": "…"}`; agreements are not listed; `[]` when they agree on everything. Check that each file parses and every reference exists. Then run `uv run code/codify.py check --run runs/codification/batch2/main --stage conflicts --agent conflicts-b07-adj` and fix every error it reports, until it reports none (do not open its source).
- `feedback.md`: the disagreements that recur, what in the sheet causes them (rule numbers), and the sheet changes that would prevent them (under 600 words); minutes per work.

Helper files only in `runs/codification/batch2/main/conflicts/conflicts-b07-adj/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 250 words: how many disagreements of each kind, the recurring causes, and the files you wrote.
