# R010 addendum 01: clarifications and additional benchmarks for R011

Dated 2026-12-31; exact time in `CHECKSUMS.txt`. Written after the freeze of R010, at the curator's
request, and before any film frequency or R011 result was seen. **The frozen files are unchanged.**
The rules (`addendum_protocol.md`) were written at 14:18 UTC, before this round of searches.

R011 should read the frozen `../handoff.csv` together with `handoff_addendum.csv`.

| file | content |
|---|---|
| `handoff_addendum.csv` | roles, dates, four lags, six layers and coding notes, one row per application (two for lager) |
| `adoption_periods.csv` | periods of the sheep programme; dates of lager |
| `benchmarks.csv` | assessment of insulin, donor matching and cancer genetics |
| `reach.csv` | penetration and absolute reach |
| `layers.csv` | the layers for all 52 catalogue entries and the new unit |
| `sources_addendum.csv` | 18 sources. `F:` in other tables means a source of the frozen catalogue |

## 1. Sheep programme and maize

The sheep programme stays the agricultural pilot. Hybrid maize stays a benchmark, reported beside it.

| period | what applied | farms |
|---|---|---|
| 1998 to 2004 | voluntary, mostly larger pedigree breeds | no rate found |
| October 2004 to September 2005 | compulsory for flocks of more than 10 ewes | 68.5 % without non-compliant lambs |
| September 2005 to June 2007 | compulsory for all flocks | about 80 % |
| after June 2007 | voluntary | no rate found |

- The adoption figure describes an obligation. It says nothing of voluntary use, and the authors
  warned that participation could fall after 2007.
- The frozen entry needs two corrections in reading: its population ("more than 10 ewes") holds only for the first
  year, and its end year, 2007, is the end of the obligation and not of the practice.
- One paper gives October 2004 as the start and another November 2004.

## 2. Lager

| date | year | what supports it |
|---|---|---|
| first commercial use of an isolated strain | 1883 | Carlsberg |
| widespread adoption | **1900** | lager outsold ale by a wide margin in the United States; grade B |
| frozen conservative date | 2015 | 89 % of world beer |

**What 1900 does and does not show.** It shows that lager was widespread and that isolated strains were
already sold and used. It does not show that most lager came from such strains; that is inferred. By 1895 only
133 lager breweries are recorded with pure-culture systems, out of thousands of breweries, although large firms
came first and stations supplied small ones. Before 1883 the yeast was kept from brew to brew as a mixture.

Lager may have been the majority in north Germany by 1873 (57 %) and 1890 (75 %). The only source opened is a blog
that transcribes a yearbook and admits an error, so these years are not used.

With the 10-year lag, lager is eligible from 2025 on the frozen date and from 1910 on the addendum date. Both
should be reported.

## 3. Lags

All lags are counted from the year of substantial adoption. Ten years is primary.

| lag | applications of the frozen handoff no longer eligible by 2026 |
|---|---|
| 0, 5 and 10 years | none |
| 20 years | lager (frozen date), HER2, BRCA, dairy insemination, genomic bulls, EGFR, HIV resistance, Srebrenica identification, polio sequencing, Cyprus screening |

- The lag also sets which works are eligible, so R011 should count works from `eligible_from_lag0`, `5`, `10`
  and `20` separately, even where no application drops out.
- "0 years" here starts at substantial adoption. In the frozen files it started at first routine use. That date is
  kept in `eligible_from_first_use`.
- With shorter lags, three borderline uses would pass the time test: HPV vaccine and antenatal screening (0 and 5 years)
  and recombinant chymosin (0 years). They do not join the handoff, and none would change the pilot.

## 4. Additional benchmarks

These were added because the scientific question concerns uses that matter to many people. They are not part of the
prespecified selection and must be reported apart from it. Visibility on screen played no part.

| candidate | verdict | main reason |
|---|---|---|
| recombinant insulin | suitable | 96.4 % of US users in the data in 2000; human insulin went from 66 % to 96 % of senior users in Nova Scotia, 1993 to 1995 |
| stem-cell donor matching (HLA) | with limits | 3.45 million typed donors, but 16,000 transplants |
| kidney matching (HLA), **new unit** `EG-ADD-01` | with limits | 88,978 US transplants classed by HLA match, 8.6 % fully matched |
| cancer genetics as one topic | **not suitable** | mixes inherited risk with tumour changes that are not inherited |
| inherited cancer risk (BRCA) | with limits | some 2 million people tested, but under the frozen share threshold |
| tumour testing (HER2) | with limits | 86 % of patients in Ireland, 2006 to 2008; about 172,000 US women a year |

- **Insulin:** an injection does not show how the insulin was made. Count insulin shown and insulin
  recognised as engineered apart.
- **Matching:** code HLA named, blood group named, and a match of unspecified kind apart.
- **Cancer:** report the two units apart and never add them.

## 5. Do the rules favour small populations?

**Yes, by construction, and the catalogue shows it.**

1. For crops, livestock, screening and surveillance the threshold is a share, with no minimum size.
2. A use with a high share always ranks above one with a low share, whatever the numbers.
3. Size is not a ranking key. Grade A comes first, which helps small countries with good registers.

| compared in people | penetration | absolute reach | place in the frozen list |
|---|---|---|---|
| BCR-ABL drugs, Sweden | 84 % | about 74 patients a year | widespread, reserve 6 |
| BRCA testing, US | 0.24 % a year | some 2 million in 17 years | narrower, reserve 14 |
| premarital screening, Iran | not found | over 2.7 million couples in 5 years | narrower, reserve 15 |
| Tay-Sachs screening | not found | over 1.4 million in 30 years | narrower, reserve 25 |

Among food uses, the sheep programme's grade also put it above maize (51 % of the US area, about 19 million hectares), hybrid
rice in China (15.7 million hectares) and the Green Revolution varieties. At most some 11,500 farms took part in it.

**Limits of this finding**
- The bias is not total. Treatment and identity uses can also qualify with a million people, which favours large countries.
- Of the six pilot choices, only the agricultural one is clearly affected. Police databases, newborn screening and hepatitis B
  vaccination each reach hundreds of thousands of people or more. Lager and food-borne bacteria had no rival in their fields.
- Whether insulin outranks hepatitis B vaccine by reach cannot be told: one counts users at a time and the other
  children each year, and no US count of insulin users was found.
- People, farms, hectares and litres are not converted into each other, and yearly counts are not compared with totals
  without saying so. Several figures are derived; `reach.csv` says how.

**Use in R011:** report penetration and reach beside each result, and do not read the pilot as the uses with the
greatest social reach. The frozen selection stays as it is.

## 6. Layers

For each application `layers.csv` separates the product or service, the activity, the biological process, the genetic
contribution and explicit recognition of genetics, with what is not enough for recognition. A work can show the
first three with no sign of genetics. The levels should therefore be coded apart, and only the last counts as
recognition. In eugenic sterilisation the genetic contribution was mostly asserted and not real.

The recognition criteria are proposals of this addendum. The curator decides them.

## Gaps

- No participation figure for sheep breeding before 2004 or after 2007.
- No share of lager brewed with isolated strains at any date.
- The German statistical yearbooks refused the connection, and the USDA acreage reports refused access.
- Of the 18 new sources, 6 were read as abstracts and 7 are web pages, three of them blog posts. The BRCA total is a press figure.
- One reviewer. The curator's request named the candidates in section 4, so their choice is not blind to their social importance.

Searches: 13 Europe PMC queries and 21 web searches on 2026-12-31 (`work/search_log.csv`). Nothing was committed.
