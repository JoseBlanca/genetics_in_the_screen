# R011 Phase A: protocol

Written 2026-12-31, before any query was run and before any yield was seen. Later changes are listed at the
end, with the date and what had been seen when they were made.

## What had been seen before writing this

- The instructions for R010, R011 and R012; `docs/HANDOFF.md`; `code/subtitle_corpus.py`.
- The archive's file list and the metadata (not the dialogue) of 1,500 random files.
- `runs/medical/selection/plan.md`, which gives earlier pilot rates for medicine and for DNA identification. The
  forensic control is therefore not blind to its expected size.
- Nothing from R010: `runs/explore/everyday_genetics/` did not exist. Yields found here are not sent to R010
  before its shortlist is frozen.

## Question

Can works that show an application of genetics be found from their dialogue when nobody says "gene" or "DNA"? This
phase tests a search. It gives no verdict on how genetics is portrayed, and no rate for the cinema as a whole.

## Frame

- Source: `cache/opus/opensubtitles_v2024_raw_en.zip`, read-only. The frame is every IMDb ID in the archive,
  whether or not the first search found anything in it.
- One file per ID: the largest, as in the first search. For a sample of titles every version is searched, to see how
  much the choice matters.
- A **title** is a film or an episode. A **cluster** is a film, or a series with all its episodes. Films and episodes
  are never pooled without saying so.
- Left out, counted by reason: IDs not in IMDb, non-fiction by IMDb genre (Documentary, News, Reality-TV, Game-Show,
  Talk-Show, of the title or its series), no genre, adult titles, video games and the like, a file under a series' own
  ID, episodes of an unknown series.
- Fewer than 100 lines of dialogue (guessed, as in the earlier medical frame): not eligible, counted as thin coverage.
- Year: IMDb's. The archive's folder year is compared with it. Undated titles form their own cell.
- Original language and country: from the archive's metadata, where any version has it. The share without it is
  reported, never guessed.

## Sample

- Clusters are split in two halves, **development** and **test**, by a hash of the cluster ID and the seed
  `R011-2026-12-31`. A series is never in both.
- Cells: split x kind (film, episode) x period (before 1960, 1960-1989, 1990-2009, 2010 on, undated).
- In each cell a simple random sample of titles: 1,500, or 200 if undated, or all if there are fewer. The probability
  of a title within its half is n/N of its cell, and it is kept in the manifest.

## Three signals, searched apart

1. **Opportunity.** A setting where the application could have come up, defined without it: cancer care, not tumour
   profiling. Rule: within 12 lines, one strong term of the setting and at least one other different term of it.
2. **Application.** The product, the action or the test, in ordinary, historical or specialist words, with a word of
   its setting within 10 lines when the phrase is ambiguous. No query may need a word of the genetic vocabulary.
   Each query says what it can establish at most: *product* (insulin is there), *practice* (somebody picks the best
   ewe to breed from), or *specialist test* (tissue typing). None establishes a production method that is not said.
3. **Attribution.** Genetic words within 6 lines of an application hit (also 2 and 20, as sensitivity). It is measured
   after the application search and never selects. Genetic words elsewhere in the title are counted apart.

Each domain has a **comparison** query of similar distance to the story and without genetics:

| Domain | Opportunity | Application | Comparison |
|---|---|---|---|
| breeding | work of a farm, stable or nursery | choosing parents, crossing, strains and varieties | feeding, fertiliser, pests, irrigation |
| brewing | making beer, wine, spirits or bread | choosing, keeping or crossing a yeast | malt, hops, temperature, barrels |
| insulin | care of diabetes | insulin | blood sugar test, diet |
| tumour | care of cancer | typing the tumour to choose the treatment | scan, biopsy to see if it is cancer |
| prenatal | care of a pregnancy | testing the unborn for a condition | ultrasound, blood pressure, pregnancy test |
| transplant | transplant or donation of organ or marrow | tissue typing, being a match | dialysis, waiting list, rejection drugs |
| forensic | investigation of a crime or a body | identifying a person from biological traces | fingerprints, ballistics |

Forensic identification is the positive control. It is reported by itself and never enters a pooled figure. Explicit
DNA is searched with its own benchmark query, only for this domain. The share of titles with explicit police DNA that
the queries *without* the word also find is the benchmark. Paternity and kinship are a separate query.

## Development and test

1. Development half: scan, read samples, correct the queries.
2. The queries are frozen: their SHA-256 goes into `freeze.json` before the test half is scanned.
3. Test half: scan once. No query changes after that.

**Reading, test half**, per domain, by simple random draw from the retrieved titles:

- up to 20 titles with an application hit (all if fewer): is it the application? which level? genetics said?
- up to 15 titles with an opportunity and no application hit: is the opportunity real? does the passage show the
  application in words the query missed?
- 15 titles outside the opportunity search, shown through a much looser word list: anything missed?

The reader is the Claude session that wrote the queries: one reader, who sees which query fired. There is no second
reading, so agreement cannot be reported, and precision may be flattering. Judgements: yes, no, unclear. Unclear counts
as no in the main figure and as yes in the upper one.

## Estimates

- Precision per domain: raw counts, a Wilson 95% interval, and a figure weighted by selection probability.
- Retrieval per 10,000 eligible covered titles, and per opportunity title, for films and episodes apart, by period.
  Weighted by selection probability; intervals by resampling clusters (seeded). The period-adjusted figure applies
  the cell rates to the frame's own mix of periods.
- When nothing is found, the upper limit is reported, not zero.
- **What cannot be estimated:** recall over all works that show the application. Nobody has a list of them. The benchmark
  gives recall only for police DNA that is also named; overlap with the catalogue says how much two searches agree.
- Silence in the subtitles is "not found in the dialogue", never "absent from the screen".

## Comparison with the first search

Done only after the test selection is written and its checksum recorded. For every retrieved title: already in the
catalogue; scored by the first search; **excluded by rule** (its DNA lines were seen and given no value as police
work); or **true miss** (no word of the first search's net in its dialogue, or words worth nothing).

## Not done in this phase

Full pass of the archive, reading by paid agents, the final candidate list. They wait for the R010 freeze or for approval.

## Changes

**2026-12-31, after reading passages of 175 title-domain pairs of the development half; test half not scanned.**

- Opportunity: one strong term and *two* other different terms, not one. Passing mentions were let in ("I'm not an organ
  donor").
- Application queries narrowed: "a new breed of", "what kind of cancer", tumour markers used for follow-up, the insulin
  spike of a sweet, "swab" on a ship, "a positive identification", blood donors, cross-matching for a transfusion.
- Application queries added: breeding of farm animals, other ferments (koji, live cultures), "something wrong with the
  baby" near a test, a match reported by the laboratory, traces of semen or saliva.
- The loose word list is applied only to the titles that are read, to save time.
- The passages of the development half served to correct the queries and were not tabulated.

**2026-12-31, after the test half was scanned and read.** `queries.toml` and `retrieval.py` are as frozen.

- The interval is computed by `estimates.py`: the same resampling of clusters, faster, and tested against the slow one.
- "Precision" was defined in reading as follows. Breeding: animals set apart as parents, crossing, or a strain or variety
  is a yes; breeding as a trade, with nothing about choice, is unclear. Yeast: the product counts as a yes, and only a
  named or inherited strain counts as practice. A drug that implies tumour typing only by outside knowledge is unclear.
- Added: original language from any file of a title; Wikipedia plots of the titles read; overlap between the words of the
  opportunity and those of the comparison.
- Not done: the equal-period adjustment. The rates follow the frame's own mix of periods and are also given by period.
