You are conflicts adjudicator heroes-conf-C-adj in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two analysts have independently coded, with the same sheet, the conflicts each work below stages. Your task is to produce, for each work, the single coding that will be the measurement: keep what they agree on, and decide each disagreement from the evidence, with a reason. Judge; do not analyse a third time.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (the analysts' sheet: read it in full first), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when you need one;
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), the fact coding, and the two analysts' conflict codings. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a disagreement turns on an episode.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (1):**
- tt0813715 — Heroes — dossier `works/dossiers/tt0813715.md`; enrichment `works/dossiers/tt0813715.enrichment.md`; facts `runs/codification/trial100/heroes_split/facts/heroes-facts-join/tt0813715.facts.json`; conflicts analyst 1 `runs/codification/trial100/heroes_split/conflicts/heroes-conf-C-c1/tt0813715.conflicts.json`; conflicts analyst 2 `runs/codification/trial100/heroes_split/conflicts/heroes-conf-C-c2/tt0813715.conflicts.json`

**Your part of the series.** *Heroes* is long, so it is split by storyline and each storyline group has its own team. You code only the units "Coyote Sands", "Fugitives", "Redemption": every entry you write carries one of these unit labels; the other storylines are coded by other teams (you may read the rest of the fact coding for context, but write nothing for its other units). Read **every one** of these episode dossiers in `works/dossiers/episodes/` (`<id>.md`, and `<id>.enrichment.md` where it exists), in full: S3E22 `tt1054844`, S3E23 `tt1054845`, S4E9 `tt1510002`, S3E14 `tt1054835`, S3E15 `tt1054836`, S3E16 `tt1054837`, S3E17 `tt1054838`, S3E18 `tt1054839`, S3E19 `tt1054840`, S3E20 `tt1054842`, S3E21 `tt1054843`, S3E24 `tt1385195`, S3E25 `tt1394706`, S4E1 `tt1486301`, S4E2 `tt1508490`, S4E3 `tt1510011`, S4E4 `tt1510012`, S4E5 `tt1510013`, S4E6 `tt1510014`, S4E7 `tt1510015`, S4E8 `tt1510016`, S4E10 `tt1510003`, S4E11 `tt1510004`, S4E12 `tt1510005`, S4E13 `tt1510006`, S4E14 `tt1510007`, S4E15 `tt1510008`, S4E16 `tt1510009`, S4E17 `tt1510010`, S4E18 `tt1582860`.

**How to decide, for each work:**
- An entry both analysts record (same code and the same conflict, perhaps labelled differently) is kept. Where they differ on a field (centrality, poles, `whose`, answer, `borne_out`, mode, violator, victims, acts), decide from the evidence by the sheet's rules.
- An entry only one analyst records: first check whether the other recorded the same conflict under another code (then it is a disagreement on the code: choose the one the sheet's key and tests support). Otherwise keep it only if it passes the sheet's thresholds on the evidence; else drop it.
- You may add an entry neither analyst found only if the evidence plainly stages it and it passes the thresholds; mark it `missed`. Rarely.
- Do not split the difference: choose, and say why in one sentence that cites the dossier, the enrichment or the fact coding.

**Write**, in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-C-adj/` only:
- one `<imdb_id>.conflicts.json` per work, in the format of `conflicts_format.md` (valid JSON, no null, every reference one that exists in the fact coding), with one more top-level list, `adjudication`: one record per disagreement settled, `{"code": "…", "conflict": "…", "issue": "presence" · "code" · "centrality" · "poles" · "answer" · "outcome" · "borne_out" · "mode" · "participants" · "claimed_good" · "vice" · "acts" · "cited" · "framing_disputed" · "situation" · "other" · "evidence" · "missed", "analyst_1": "<what it coded>", "analyst_2": "<what it coded>", "decision": "…", "reason": "…"}`; agreements are not listed; `[]` when they agree on everything. Check that each file parses and every reference exists.
- `feedback.md`: the disagreements that recur, what in the sheet causes them (rule numbers), and the sheet changes that would prevent them (under 600 words); minutes per work.

Helper files only in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-C-adj/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 250 words: how many disagreements of each kind, the recurring causes, and the files you wrote.
