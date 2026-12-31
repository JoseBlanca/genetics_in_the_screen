You are conflicts adjudicator conflicts-b21-adj in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two analysts have independently coded, with the same sheet, the conflicts each work below stages. Your task is to produce, for each work, the single coding that will be the measurement: keep what they agree on, and decide each disagreement from the evidence, with a reason. Judge; do not analyse a third time.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (the analysts' sheet: read it in full first), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when you need one;
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), the fact coding, and the two analysts' conflict codings. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a disagreement turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (1):**
- tt0213327 — Andromeda — dossier `works/dossiers/tt0213327.md`; enrichment `works/dossiers/tt0213327.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b21-c1/tt0213327.facts.json`; conflicts analyst 1 `runs/codification/batch4/main/conflicts/conflicts-b21-c1/tt0213327.conflicts.json`; conflicts analyst 2 `runs/codification/batch4/main/conflicts/conflicts-b21-c2/tt0213327.conflicts.json`
    - settled storylines (units): Ep 1.5 "Double Helix" (episode: tt0512235); Ep 1.9 "A Rose in the Ashes" (episode: tt0512215); The reincarnated Progenitor (arc: tt0512256, tt0512310, tt0512246, tt0512312, tt0512233, tt0512231, tt0512265, tt0512302); Ep 1.15 "Forced Perspective" (episode: tt0512242); Ep 1.18 "The Devil Take the Hindmost" (episode: tt0512271); Ep 2.8 "Home Fires" (episode: tt0512245); Genetic purity: Genites and Templars (arc: tt0512246, tt0512309, tt0512217); Ep 3.14 "The Right Horse" (episode: tt0512288); Ep 4.14 "The Others" (episode: tt0512285); Ep 5.3 "Phear Phactor Phenom" (episode: tt0512260); The mother of the Nietzscheans (arc: tt0512264, tt0512255, tt0512259, tt0512257, tt0512277)

(A line "settled storylines" under a series gives its units, the fact coding's.)

**How to decide, for each work:**
- An entry both analysts record (same code and the same conflict, perhaps labelled differently) is kept. Where they differ on a field (centrality, poles, `whose`, answer, `borne_out`, mode, violator, victims, acts), decide from the evidence by the sheet's rules.
- An entry only one analyst records: first check whether the other recorded the same conflict under another code (then it is a disagreement on the code: choose the one the sheet's key and tests support). Otherwise keep it only if it passes the sheet's thresholds on the evidence; else drop it.
- You may add an entry neither analyst found only if the evidence plainly stages it and it passes the thresholds; mark it `missed`. Rarely.
- Do not split the difference: choose, and say why in one sentence that cites the dossier, the enrichment or the fact coding.

**Write**, in `runs/codification/batch4/main/conflicts/conflicts-b21-adj/` only:
- one `<imdb_id>.conflicts.json` per work, in the format of `conflicts_format.md` (valid JSON, no null, every reference one that exists in the fact coding), with one more top-level list, `adjudication`: one record per disagreement settled, `{"code": "…", "conflict": "…", "issue": "presence" · "code" · "centrality" · "poles" · "answer" · "outcome" · "borne_out" · "mode" · "participants" · "claimed_good" · "vice" · "acts" · "cited" · "framing_disputed" · "situation" · "other" · "evidence" · "missed", "analyst_1": "<what it coded>", "analyst_2": "<what it coded>", "decision": "…", "reason": "…"}`; agreements are not listed; `[]` when they agree on everything. Differences only in which action numbers, relations or ideas an entry lists (`acts`, `evidence.actions`, the citations) are merged by the sheet's citation minimum without a record (curator, 2026-12-22). Check that each file parses and every reference exists. Then run `uv run code/codify.py check --run runs/codification/batch4/main --stage conflicts --agent conflicts-b21-adj` and fix every error it reports, until it reports none (do not open its source).
- `feedback.md`: the disagreements that recur, what in the sheet causes them (rule numbers), and the sheet changes that would prevent them (under 600 words); minutes per work.

Helper files only in `runs/codification/batch4/main/conflicts/conflicts-b21-adj/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 250 words: how many disagreements of each kind, the recurring causes, and the files you wrote.
