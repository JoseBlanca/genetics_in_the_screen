# Event coding of the remaining works: launch log (2026-12-23)

All coders: general-purpose agents on Claude Opus 5.6 (the session's model), prompt of `HANDOFF_event_coding.md`, at most
5 at a time. All were launched after the maker rule was in `definitions.md`. 8 works each, except `r12` (7) and `x1` (2).

| Folder | Tokens | Seconds |
|---|---|---|
| r01 | 103,417 | 152 |
| r02 | 100,612 | 159 |
| r03 | 93,085 | 137 |
| r04 | 110,238 | 154 |
| r05 | 96,065 | 122 |
| r06 | 104,685 | 143 |
| r07 | 104,877 | 139 |
| r08 | 138,090 | 156 |
| r09 | 102,772 | 147 |
| r10 | 102,204 | 144 |
| r11 | 100,492 | 142 |
| r12 | 98,362 | 148 |
| s1 (second reading) | 96,086 | 126 |
| x1 (recoded under the maker rule) | 61,166 | 70 |
| x2 (tt9288892 with its episode dossiers) | 71,872 | 50 |
| Total | 1,484,023 | |

- `s1`: 8 works drawn from the 95 sorted as in `remaining_works.csv`, `random.Random(20261223).sample(works, 8)`.
- Agreement of `s1` with the first reading, by the measure of `agreement.py` (medium terms, all events, whole event): 0.80.
- `x1` holds the new codings of tt4578118 and tt0805960; the old ones stay in `c3/` and `u3/`. An analysis must read one or the other.

## Decisions of the curator after the report (2026-12-23)

- tt5337806 has a different story each season: moved to the waiting works (now 16) in `remaining_works.csv`. Its coding of
  season 2 is kept in `r02/waiting_units/`, out of reach of the scripts. So 94 works of this run count as coded.
- tt3695904 (Part 1 of a two-part story) keeps the coding of the whole story; Part 2 (tt3695910) is not coded apart.
- tt9288892 is coded again with its episode dossiers, which tell the ending, in `x2/`; the first coding stays in `r10/`. An
  analysis must read the one in `x2/`.
- In `x2/`, event 13 was corrected by the session from the subtitles of episode 11, which has no dossier (see the file's `notes`).
