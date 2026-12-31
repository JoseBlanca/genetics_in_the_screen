# Established applications of genetics (R010)

A review of which uses of genetics were in real, established use, where and since when. It was made
from external evidence only and frozen on 2026-12-31 (14:10:55 UTC) before any film data was seen.

## Files

| file | content |
|---|---|
| `protocol.md` | rules, written before the evidence search; one amendment, dated |
| `catalogue.csv` | 52 applications: 18 widespread, 15 narrower, 19 borderline |
| `sources.csv` | 89 claims from 83 documents, with link, place in the document and role (scale, genetics, date, benefit, harm, context) |
| `exclusions.csv` | 22 borderline cases, 5 excluded and 2 not assessed, with reasons |
| `selection.csv` | pilot and ranked reserve, made by a script from the catalogue alone |
| `selection_sensitivity.csv` | the pilot under other lags and other ranking orders |
| `handoff.csv` | the frozen list for R011: IDs, descriptions, settings, dates, what counts and what does not |
| `CHECKSUMS.txt` | time and SHA-256 of all the above |
| `work/` | search log, scripts, passages read, first version of the protocol |

To check the freeze: `shasum -a 256 -c CHECKSUMS.txt`. The tables come from `work/build.py`, `work/select_pilot.py`
and `work/freeze.py`.

## Pilot

| field | application | evidence of adoption | eligible from |
|---|---|---|---|
| food and farming | sheep bred for scrapie resistance with genotyped rams | about 80 % of Dutch farms complied, 2005 | 2015 |
| industry and fermentation | lager brewing with maintained yeast strains | 89 % of world beer, 2015 | 2025 |
| treatment | recombinant hepatitis B vaccine | 68 % of US young children, 1995 | 2005 |
| testing and screening | newborn blood screening | 98 to 99 % of UK infants, 1974 | 1984 |
| identity and kinship | police DNA database | 1.73 million people, UK, 2002 | 2012 |
| surveillance and conservation | molecular typing of food-borne bacteria | 46 of 50 US states, 2000 | 2010 |

**Benchmark:** hybrid maize (51 % of the US maize area in 1943, eligible from 1953). It is the
widespread use with the longest time since adoption, so lack of time cannot explain a low yield, and
it adds conventional crop breeding. It is reported apart from the pilot.

**First reserves:** human insulin, dairy insemination with selected bulls, paternity testing, HLA donor
matching, genomic selection of bulls.

### How firm the selection is

- Five fields give the same pilot in every variant, with one exception: with a 20-year lag, lager
  drops out and no industrial use replaces it.
- **The food pilot is fragile.** The sheep programme wins because it has grade A evidence and an earlier
  date than dairy insemination (2005 against 2007). Hybrid maize replaces it if date counts before
  grade, or with a 20-year lag. Maize has grade B only because its yearly shares were read in works
  that quote the USDA, not in the USDA tables. The sheep programme is also small and national.
- **The lager date is an artefact.** It comes from the only dated share that was opened. Lager was
  dominant decades earlier, so "eligible from 2025" is far too late in practice. The date of first
  use (1883) is in the handoff.
- The thresholds (50 %, 1 million people, and so on), the 10-year lag and the ranking order are the
  reviewer's judgement.
- The rules were written before the search, but the reviewer gave the grades and dates knowing the
  rules, and could foresee most of the result before the script was run. No rule was changed for it.

## Brewing: which practice in which period

| period | practice | evidence |
|---|---|---|
| before 1883 | yeast passed from batch to batch; mixed strains kept without isolation | background in the reviews, no figure |
| 1883 to 1893 | one cell isolated and multiplied (Hansen, Carlsberg) | plants in 173 breweries in 23 countries in ten years |
| 20th century | pure lager strains kept and shared; most British ale brewers held out until the 1960s | Anderson, *Brewery History* 121 |
| about 2000 on | strains typed and sequenced; two lager lineages and their hybrid origin described | research; no figure of routine use in breweries |
| 2011 on | new hybrids bred after the wild parent was found; engineered strains | feasibility; a review of 2017 says the new hybrids had not yet been applied industrially |

Only the traditional part (selected, maintained strains) is in the main list. The molecular part is
borderline.

## Matching donors

HLA matching (`EG-TREA-03`) is in the main list. Blood-group compatibility (`EG-TREA-08`) is
borderline: the source counts transfusions and not typing. Matching by size or urgency is excluded
because it uses no inherited marker.

## Scale is not benefit

Only rows with the role `scale` in `sources.csv` support adoption. Benefit and harm are kept apart, and
some cut against common belief: the early yield advantage of hybrid maize was 7 to 9 % and not 15 to
20 %, and a Cochrane review found no relevant clinical difference between human and animal insulin.
The Cyprus programme is the one case whose figure is an outcome (births) and not coverage.
Eugenic sterilisation is included as a harmful use based on a false or abused claim of heredity.

## Inconsistencies between sources

- **Modern wheat and rice:** two FAO tables give different shares for similar years.
- **Lager:** 89 % of volume in one review, 84 % of consumption in another.
- **Sterilisation in Germany:** at least 400,000 approved, or about 350,000 carried out.
- **Engineered soybean, 2000:** over 60 % in the paper; 54 % in a search summary that could not be opened.
- **DNA exonerations:** 145 to 2003 in one source and 375 to 2020 in another, with different definitions.
- **"Human" insulin** in the 1980s included modified pig insulin, so British counts of that time overstate
  the recombinant product.

## Gaps

- **Dates are late estimates.** Each is the first year for which an opened source shows the threshold.
  This matters most for lager, dairy insemination, paternity testing, insulin and recombinant chymosin.
- **Sites that could not be read:** USDA statistics (ERS, NASS, ARS), the Promega and Aarhus pages, NBER, the
  Registry of Exonerations and others (certificate errors or refused access). None was bypassed.
- **Influenza vaccine strains:** one search was refused by the search tool's safety filter and was not repeated.
- **Not searched for adoption:** other recombinant medicines, gene therapy.
- **No adoption figure found:** marker-assisted crops, broiler lines, wine yeasts, penicillin strains, industrial
  enzymes, amino acids, blood typing, zoo breeding, ancient DNA.
- **Bias:** sources are in English, and mostly from North America and Europe.
- **Reading:** 39 documents in full text, 24 web pages, 20 abstracts. For long documents the relevant
  passages were found by search and read, not the whole text.
- One reviewer, with no second reading of grades or dates.

## Searches

All on 2026-12-31: 103 Europe PMC queries and 72 web searches, listed in `work/search_log.csv`. The number
of hits was not recorded for the web searches.

## Blinding and prior exposure

Not opened before the freeze: film entries, codings, results, the manuscript, R011 and any other
request. No search combined genetics with film. The project instructions say to read
`docs/HANDOFF.md` first; it was deliberately not read, because it describes the film project's state.

What had been seen before the protocol:
- the project's `CLAUDE.md` and the coding skill (which mentions a pilot of about 100 works);
- the titles, not the contents, of the project's memory notes, some of which name themes of the study;
- recent commit subjects and names of untracked folders, such as those on assisted reproduction, therapy
  and the visibility of genetics;
- the file names in `.agent_collaboration`.

None of these gave a frequency of any application on screen. The reviewer is a language model and has
general knowledge of films from its training, which cannot be removed; the script-made selection limits its
effect.

## Changes outside this folder

Only the normal download cache (`cache/http/`), written by `code/webget.py`. Nothing was committed.
