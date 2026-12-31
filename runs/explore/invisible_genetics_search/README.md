# R011 Phase A: finding applications without genetic words

31 December 2026. A test of a search, not a result about how genetics is portrayed. The plan is in `protocol.md`.

> **Note added after Phase B, 2026-12-31. No result below was changed.**
> - Phase B is done: see `phase_b/README.md`. "Phase B waits", "still to do" and "no candidate list exists" describe the state before it.
> - "157 of the 229" and "38 of the 60" leave out titles that the first search saw and gave no value by its rule on police DNA. With them, 160 and 39.

## In short

- **It works, unevenly.** In a held-out sample of 11,967 films and episodes (237 with too little dialogue to use), the search retrieved 229 cases in six
  applications. Of the 98 read, 60 were right.
- **Most of what it finds is new to the first search.** The first search gave nothing to 157 of the 229 (69%), and to 38
  of the 60 confirmed ones. It was looking for stories about genetics, so this is not a fault of it.
- **Genetics is rarely named there.** A genetic word is within six lines in 14 of the 229. In 178 there is none in the
  whole dialogue.
- **Two applications are close to the limit of the method.** Choosing or keeping a brewing yeast appeared twice in the
  sample. Tumour typing was confirmed once. Insulin is found easily, but nobody says how it is made.
- **Phase B waits.** R010 has not published `handoff.csv`.

## What was searched

The archive has 444,500 titles with an IMDb number; 379,003 are fiction films or episodes and form the frame
(`frame_counts.csv`). 24,025 were drawn, spread over films and episodes and over four periods, and split by series into a
half for writing the queries and a half for testing them. The queries were frozen before the test half was opened
(`freeze.json`).

## Results by application (test half)

| Application | Retrieved | Read | Right | Unclear | Share right (95%) | Films per 10,000 | Episodes per 10,000 |
|---|---|---|---|---|---|---|---|
| Crop and livestock breeding | 97 | 20 | 12 | 6 | 60% (39-78) | 91 (63-119) | 49 (28-70) |
| Brewing and baking yeast | 13 | 13 | 6 | 1 | 46% (23-71) | 19 (5-32) | 18 (4-35) |
| Insulin | 45 | 20 | 17 | 0 | 85% (64-95) | 59 (37-85) | 43 (20-67) |
| Tumour typing | 5 | 5 | 1 | 3 | 20% (4-62) | 9 (0-21) | 8 (0-20) |
| Prenatal testing | 22 | 20 | 9 | 2 | 45% (26-66) | 22 (8-36) | 28 (12-48) |
| Donor matching | 47 | 20 | 15 | 1 | 75% (53-89) | 42 (23-60) | 62 (36-92) |
| *Control: police identification, "DNA" not used* | 150 | 20 | 11 | 5 | 55% (34-74) | 118 (88-153) | 188 (124-258) |

The rates count everything **retrieved**, right or wrong. Multiply by the share right for a rough figure of true cases.
The control is never added to the others.

What the confirmed cases can show:

- **Breeding:** 11 of 12 describe a practice, such as breeding for brave bulls or keeping a foreign strain out of a herd.
- **Yeast:** 4 of 6 only show yeast as an ingredient. The two practices are a brewer whose yeast descends from an old
  Bavarian one, and a firm that loses its yeast to a rival. Neither shows breeding of yeasts.
- **Insulin:** all 17 are the product. None says where it comes from.
- **Donor matching:** 5 of 15 speak only of blood group, 6 say "a match" and no more, 4 name tissue typing.
- **Tumour typing:** the one clear case, *I'm Livin' It* (2019), chooses a drug by the "ALK" type of a lung cancer and
  never says it is genetic.

## The positive control

- Police DNA is named in 210 test titles. Without the word, the search finds 21% of those films (12-31) and 31% of those
  episodes (21-40).
- Many of the 210 are not police identification at all. Among the 12 confirmed by reading, it finds 8.
- So even for the most visible application, ordinary words miss a good part. This says nothing exact about the other
  applications, which have other vocabularies.
- **Rule or miss:** the first search saw all 210. It gave 70 of them no value, by the rule on police DNA; the other 140
  scored. None is a true miss. Paternity and kinship (22 titles, 12 of 12 read were right) are
  counted apart; the first search gave nothing to 10.

## Opportunities

| Setting | Setting is real, of 15 read | Titles with the application, per 100 with the setting: films | Episodes |
|---|---|---|---|
| Farm, stable, nursery | 9 | 3 (1-6) | 8 (2-18) |
| Brewing, wine, bread | 9 | 0 of 21 titles | 0 of 16 titles |
| Diabetes | 7 | 32 (13-52) | 36 (4-64) |
| Cancer | 10 | 4 (0-9) | 5 (0-12) |
| Pregnancy care | 9 | 3 (0-7) | 9 (2-19) |
| Transplant | 10 | 31 (17-45) | 43 (30-57) |
| Crime (control) | 13 | 8 (5-10) | 14 (9-19) |

- The settings are loose: outside the control, a third to a half of those read were not clearly real. They must be tightened, or read,
  before the second denominator is used.
- In the 90 titles read outside the control, with the setting and no application, one was missed ("herd sire") and one
  more is implied (a diabetic who needs "medication").
- In the 105 titles read outside every setting, nothing was missed. With 15 per application, up to 20% could still be.
- Of the 229 cases, 156 are **outside** their setting, often in a remark. The second denominator leaves those out. Donor
  matching is the exception: 34 of 47 are inside.

## Uses seen and not said

Of the 90 titles with a setting and no application, 40 have an English Wikipedia article, and none mentions the
application. That is weak evidence: of 51 titles where the dialogue has the application, only 6 articles mention it.
**No scene was watched.** Silence in the subtitles is not absence from the screen.

## What is known to be wrong

1. **One reader, not blind.** I wrote the queries and judged the results. There is no agreement figure.
2. **"Amniotic fluid" should go.** Of its seven prenatal hits, six were wrong and one unclear. Removing it changes the
   frozen queries, so it needs a new test sample.
3. **The comparisons are slightly favoured.** Some settings share words with their comparison (ultrasound, dialysis).
   Without them, comparison hits inside the setting fall from 381 to 339 in the development half
   (`tables/comparison_overlap_development.csv`). Separate the words before comparing.
4. **Wrong dialogue files.** At least two of the titles read carry the words of a later work (a 1922 serial, a 1974
   film). Old periods suffer most.
5. **Language of origin.** Unknown for almost all episodes (99%) and about half of the films, so translated works cannot
   be separated. Country has the same gap (`tables/coverage.csv`).
6. **Other files of the same title** mostly agree: 89% of them find the application too (54% for yeast). In 400 titles
   with nothing found, another file added two (`tables/versions.csv`).
7. **The cuts are guesses:** 100 lines of dialogue, windows of 12, 10 and 6 lines.

**What cannot be estimated:** how many works show an application and are never retrieved. The control gives that only for
police DNA that is also named. Overlap with our catalogue (7 of the 229 titles) is not a recall.

## Proposed comparisons (for Phase B, not final)

| Application | Compared with |
|---|---|
| Donor matching | dialysis, waiting list, rejection drugs |
| Prenatal testing | ultrasound, blood pressure |
| Tumour typing | scan, or biopsy to see if it is cancer |
| Insulin | another injected medicine with no genetic part; the blood sugar test tried here is a test, not a product |
| Breeding | fertiliser, pests, irrigation |
| Yeast | malt, hops, barrels |
| Police DNA | fingerprints |

## What a full pass would take

- **Search:** 60 seconds for 12,000 titles on this machine, so about 30 minutes for 379,003, with 10 processes and no
  downloads. The hits would take about 12 MB.
- **What it would bring:** about 8,200 title-application pairs in the six applications, and 6,400 for the control.
  Of the 8,200, roughly: breeding 2,300, donor matching 2,100, insulin 1,800, prenatal 1,000, yeast 700, tumour typing
  300. The margins are wide (tumour typing: 0 to 800).
- **Reading:** a passage is about 250 tokens, so all 8,200 are some 2 million tokens for one reader, before
  instructions and answers. A whole dialogue is about 5,000 words. I would draw a sample, not read them all.

## Decisions for Jose

1. **Full search of the archive?** It is cheap and needs no AI. *Recommendation: yes, after R010 freezes and the queries
   are corrected.* The rare applications cannot be studied from a sample.
2. **A fresh test sample?** Any correction uses up this test half. *Recommendation: yes, drawn from titles not used here.*
3. **A second, blind reader?** *Recommendation: yes, on about 100 passages, before any rate is quoted.*

## Phase B, still to do

When `runs/explore/everyday_genetics/handoff.csv` and its checksum exist: match its applications and dates to the
queries, settle the settings and comparisons, and write `candidates.csv` with a separate key. No candidate list exists now.

## Files

| File | What it holds |
|---|---|
| `protocol.md`, `queries.toml` | the plan with its changes; the queries |
| `retrieval.py`, `run.py`, `estimates.py`, `plots.py`, `overlap.py` | the code; `run.py` lists its steps |
| `tests/`, `check.sh` | 58 tests; the project's checks on this folder |
| `sample_manifest.csv` | the titles drawn, with probability, series and place in the archive |
| `selection_test.csv` and `.json` | what was retrieved, and its checksum, written before looking at the first search |
| `first_search.csv` | what the first search had done with each |
| `reading_draw_test.csv`, `readings_test.csv` | what was read, with its probability, and the judgements |
| `tables/` | rates, precision, attribution, control, coverage, versions |
| `scratch/` | passages of dialogue and plots; ignored by git |
