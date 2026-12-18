You are conflicts adjudicator heroes-conf-B-adj in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two analysts have independently coded, with the same sheet, the conflicts each work below stages. Your task is to produce, for each work, the single coding that will be the measurement: keep what they agree on, and decide each disagreement from the evidence, with a reason. Judge; do not analyse a third time.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (the analysts' sheet: read it in full first), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when you need one;
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), the fact coding, and the two analysts' conflict codings. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a disagreement turns on an episode.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (1):**
- tt0813715 — Heroes — dossier `works/dossiers/tt0813715.md`; enrichment `works/dossiers/tt0813715.enrichment.md`; facts `runs/codification/trial100/heroes_split/facts/heroes-facts-join/tt0813715.facts.json`; conflicts analyst 1 `runs/codification/trial100/heroes_split/conflicts/heroes-conf-B-c1/tt0813715.conflicts.json`; conflicts analyst 2 `runs/codification/trial100/heroes_split/conflicts/heroes-conf-B-c2/tt0813715.conflicts.json`

**Your part of the series.** *Heroes* is long, so it is split by storyline and each storyline group has its own team. You code only the units "Shanti virus", "The formula": every entry you write carries one of these unit labels; the other storylines are coded by other teams (you may read the rest of the fact coding for context, but write nothing for its other units). Read **every one** of these episode dossiers in `works/dossiers/episodes/` (`<id>.md`, and `<id>.enrichment.md` where it exists), in full: S1E21 `tt1000400`, S2E1 `tt1041277`, S2E2 `tt1054841`, S2E3 `tt1054846`, S2E4 `tt1054847`, S2E5 `tt1054848`, S2E6 `tt1054849`, S2E7 `tt1054850`, S2E8 `tt1054851`, S2E9 `tt1054852`, S2E10 `tt1054831`, S2E11 `tt1054832`, S3E1 `tt1185907`, S3E2 `tt1185912`, S3E3 `tt1185913`, S3E4 `tt1185914`, S3E5 `tt1185915`, S3E6 `tt1185916`, S3E7 `tt1185917`, S3E8 `tt1185918`, S3E9 `tt1185919`, S3E10 `tt1185908`, S3E11 `tt1185909`, S3E12 `tt1054833`, S3E13 `tt1054834`.

**How to decide, for each work:**
- An entry both analysts record (same code and the same conflict, perhaps labelled differently) is kept. Where they differ on a field (centrality, poles, `whose`, answer, `borne_out`, mode, violator, victims, acts), decide from the evidence by the sheet's rules.
- An entry only one analyst records: first check whether the other recorded the same conflict under another code (then it is a disagreement on the code: choose the one the sheet's key and tests support). Otherwise keep it only if it passes the sheet's thresholds on the evidence; else drop it.
- You may add an entry neither analyst found only if the evidence plainly stages it and it passes the thresholds; mark it `missed`. Rarely.
- Do not split the difference: choose, and say why in one sentence that cites the dossier, the enrichment or the fact coding.

**Write**, in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-B-adj/` only:
- one `<imdb_id>.conflicts.json` per work, in the format of `conflicts_format.md` (valid JSON, no null, every reference one that exists in the fact coding), with one more top-level list, `adjudication`: one record per disagreement settled, `{"code": "…", "conflict": "…", "issue": "presence" · "code" · "centrality" · "poles" · "answer" · "outcome" · "borne_out" · "mode" · "participants" · "claimed_good" · "vice" · "acts" · "cited" · "framing_disputed" · "situation" · "other" · "evidence" · "missed", "analyst_1": "<what it coded>", "analyst_2": "<what it coded>", "decision": "…", "reason": "…"}`; agreements are not listed; `[]` when they agree on everything. Check that each file parses and every reference exists.
- `feedback.md`: the disagreements that recur, what in the sheet causes them (rule numbers), and the sheet changes that would prevent them (under 600 words); minutes per work.

Helper files only in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-B-adj/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 250 words: how many disagreements of each kind, the recurring causes, and the files you wrote.
