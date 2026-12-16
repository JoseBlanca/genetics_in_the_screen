# Facts trial, round 1: launch log

2026-12-16. Plan: `tmp/handoff.md` (approved by the curator 2026-12-16). Sheet as used:
`sheets_used/` (copies of `docs/agent_docs/sheets/facts.md`, `facts_format.md`,
`facts_appendix_examples.md`). Coders read only those three files and the dossiers. Prompts:
`prompts/` (`coder_template.md`; F2 gets the works in reverse order, to spread fatigue).

Works (8 of the 21 trial works; none of the 6 held out): tt3967856 *Okja*, tt1334260 *Never Let Me
Go*, tt21209692 *The Good Fight* "The End of a Saturday", tt0098107 *Looking for Eternity*,
tt0388629 *One Piece*, tt0088960 *Creator*, tt0083959 *Forbidden World*, tt0901230 *The Many Loves
of Dobie Gillis* "It Takes Two".

Note: the sheet names *Never Let Me Go* as the example of `access: imposed` (§7) and of a clone's
ordinary jealousy (S1); those two points are not blind tests.

| Agent | Model | Writes to | Status |
|---|---|---|---|
| F1 | Opus | `F1/` | done: 8 works, 114 actions (One Piece 36, in 2 units) |
| F2 | Sonnet | `F2/` | done: 8 works, 89 actions (One Piece 25, in 2 units) |

Comparison: `../compare_facts.py` (validation of the new format, comparison by name and by sets,
the six-fix checks), tests in `../scripts_scratch/test_compare_facts.py` (6 pass). Run from
`trials/facts/`: `uv run compare_facts.py --round round1`.

Both done 2026-12-16; comparison run (`comparison.md`), report `report.md`: four decisions for the
curator, none applied yet.
