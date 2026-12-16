# Tags trial: launch log

2026-12-16. Vocabulary: `../../tags_review.md` (curator, 2026-12-16). Works: the 21 trial works
(`../judgements/works.json`). Tag list with each tag's source: `tag_list.json`; the coder's output,
fixed for both sheets: `coder_format.md`; format metadata for the 21 works, extracted from the IMDb
dump and the Wikidata genres (no coder or script opens `data/titles/`): `metadata.json`.

In the trial the coders hand-code 48 tags: the 28 coded in production and the 20 derivable from the
facts and conflicts, hand-coded once to calibrate the derivations. `anthology` and the six metadata
tags are only derived.

| Agent | Task | Writes to | Status |
|---|---|---|---|
| writer_A | tags sheet A | `sheets/A/tags.md` | done: 104 lines |
| writer_B | tags sheet B | `sheets/B/tags.md` | done: 104 lines |
| scripts | `derive_tags.py`, `compare_tags.py` | `trials/tags/` | launched |

Next: check both sheets against `tags_review.md`; round 1 with coders A1, A2, B1, B2 (one Sonnet).

## Round 1

Sheets as used: `round1/sheets_used/`. Coders read only their sheet, the coder format, the tag list
and the dossiers. Prompts: `round1/prompts/`.

| Agent | Sheet | Model | Status |
|---|---|---|---|
| A1 | A | default (Opus) | launched |
| A2 | A | default (Opus) | launched |
| B1 | B | default (Opus) | launched |
| B2 | B | Sonnet | launched |
