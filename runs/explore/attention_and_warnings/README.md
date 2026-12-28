# Books, screen topics and screen warnings

Exploration of 2026-12-28. Question: when a genetic topic is more prominent in books, is it also more prominent on
screen, do stories warn about it more, and does a story about it become more likely to warn? It reads the v1 snapshot
(584 coded works, to batch 6) and changes nothing in it. Not reviewed or promoted (see `../README.md`).

## Answer

1. **Topic in books and on screen: only partly.** Genetic engineering corresponds clearly, genetic testing rises in both
   (so do many things), human cloning depends on the measure, eugenics goes the opposite way.
2. **Warnings and books: weak, and mostly through the topic.** More stories about a topic bring more of its warnings.
3. **Warning, given the topic: no change detected.** Stories about genetic engineering or cloning carry the topic's own
   warning about as often in every period. For testing and eugenics the works are too few to say.

The idea of a shared cultural conversation gets support for one topic of four, is compatible with two and is not supported
for the fourth. Nothing here shows direction or cause.

## Results

Correlations are Spearman's, over the eleven five-year periods from 1970, each topic's books against its own screen line.
They describe eleven smooth, trending points; they are not tests, and no p-values are given.

| topic | books | catalogue, levels | changes between periods | trend removed | own warning, all coded works |
|---|---|---|---|---|---|
| Genetic engineering | US / fiction | 0.80 / 0.73 | 0.53 / 0.68 | 0.92 / 0.72 | 0.70 / 0.21 |
| Genetic testing | US / fiction | 0.77 / 0.74 | 0.02 / 0.16 | 0.10 / 0.15 | 0.47 / 0.48 |
| Human cloning | US / fiction | 0.00 / 0.45 | 0.41 / 0.79 | 0.54 / 0.61 | 0.26 / 0.78 |
| Eugenics | US / fiction | -0.74 / -0.45 | -0.27 / 0.55 | 0.26 / 0.36 | -0.21 / 0.08 |

Works with the topic's own warning, of the coded works with the topic (95% interval):

| topic | to 1979 | 1980-99 | 2000-09 | 2010 on |
|---|---|---|---|---|
| Genetic engineering | 5 of 11 | 44 of 94, 47% (37-57) | 43 of 81, 53% (42-64) | 48 of 119, 40% (32-49) |
| Genetic testing | 1 of 1 | 1 of 4 | 6 of 16, 38% (18-61) | 6 of 25, 24% (11-43) |
| Human cloning | 6 of 13 | 13 of 28, 46% (30-64) | 16 of 38, 42% (28-58) | 21 of 47, 45% (31-59) |
| Eugenics | 6 of 12 | 9 of 13, 69% (42-87) | 11 of 18, 61% (39-80) | 21 of 28, 75% (57-87) |

- **Genetic engineering.** On screen it jumps from 2 of 18 works (1970-74) to 20 of 32 (1980-84); US books peak in 1985-89.
  The match holds with other period boundaries (US books 0.78 to 0.90), but not with a vocabulary that adds "genetically
  engineered", "genetically modified" and "gene editing" (-0.02): books changed words and kept talking, while the share on screen fell.
- **Genetic testing.** The whole match is a common upward trend: nothing is left once it is removed. Eugenics in books matches
  *testing* on screen even better (0.88), which shows how little two rising lines prove.
- **Human cloning.** US books come after 1997; genetics fiction had the topic in the 1970s, as English fiction books did.
  Per 10,000 IMDb titles the match with US books is 0.72, but cloning in US books then matches genetic testing (0.85) and
  engineering (0.72) on screen as well, so it is not specific to the topic.
- **Eugenics.** US books return to it (0.43 per million in 1985-89, 2.1 in 2020-22) while its share of the genetics works
  falls (6 of 29 in 1975-79, 15 of 228 from 2020). The number of works does not fall: the rest grew faster.
- **More stories or more warning?** From before 1980 to 2010 on, works that have genetic engineering and a warning tied to it
  go from 15% to 49% of the coded works. Of those 35 points, 33 come from more works with the topic (`decomposition.csv`).
- **Who comes first: not answerable.** Engineering in US books fits as well one period after the screen (0.81) as in the same one
  (0.80), and the other topics show no consistent lag. `lags.csv` has every lag computed, none chosen.
- **Own topic against the others** (`own_and_other_topics.csv`). On average a topic's books fit its own screen line better than the
  other topics' (US 0.21 against -0.16; fiction 0.37 against -0.14), with only four topics.

### Does the early cloning survive with people only?

Yes, as a share of genetics fiction. Of the 17 works of the 1970s with cloning, 15 clone people: 5 of 18 works in 1970-74 (28%)
and 10 of 29 in 1975-79 (34%; 20-53), against 83 of 271 (31%) in 1995-2004. It is not an early peak of cinema: per 10,000 IMDb
fiction titles the 1970s have 2 to 5 such works and 1995-2004 has 12 to 14. "Early presence" is safe, "early peak" is not.

### Do changing words explain eugenics?

Not the divergence: every US vocabulary tried rises while the screen share falls (-0.71 to -0.87). They do change what the rise
means. Words about eugenics as history ("eugenics movement", "eugenicist"...) grow about tenfold from 1985-89 to 2020-22, the core words fivefold,
so part of the return is probably writing about the past. The screen tag needs no such word: it is given by what the story shows.

## Correspondence table

`mapping.csv` has every pair with its reason; it was written from the definitions in the warnings and tags sheets, before any
trend was computed, and not changed since. *Direct*: the warning's definition is about the topic. *Thematic*: it often goes with it.

| topic | words | catalogue tag | coded tag | direct warnings |
|---|---|---|---|---|
| Genetic engineering | as in v1 | `genetic_engineering` | the same | A5, A1 |
| Genetic testing | as in v1 | `genetic_testing` | `predictive_testing` | B7 |
| Human cloning | as in v1 | `cloning`, people only | `cloning` with a human clone | C2 |
| Eugenics | as in v1 | `eugenics` | the same | B2, B1 |
| Germ weapons | as in v1 | `bioweapon` | the same | A3, A4 |
| GM food | as in v1 | `gmo` | the same | A10 (7 works in all) |
| Mutants; test-tube babies; recombinant DNA | as in v1 | `mutants`; `donor_conception`; none | the same | none defensible |

- **The weakest pair is genetic engineering.** No warning is about the method: A5 and A1 also cover serums, mutagens, clones and hybrids,
  and 48 of the 132 works with A5 do not have the topic.
- **Testing and discrimination** cannot be one topic: the discrimination tag is mostly mutants and made beings. B7 is about tests; C1 and D1,
  about labels and hatred, need no test and stay thematic.
- **A second measure needs no mapping:** any warning, whatever its code, that has among its acts one of the topic's science
  ("tied"). It is near its ceiling (cloning 96-100%), so it says that these stories almost always warn, and cannot show change.

## How it was counted

- **Works.** Catalogue: 1304 works from 1588 entries, as in v1's `books_and_films` (a series and its episodes are one). Coded: the 560
  rated works; 24 with tags only are left out, as in the fears analysis. A work counts once per topic, period and measure, whatever its
  storylines and warnings; a series has the warnings of all its storylines and its first year. A coded episode is a work, with its own year.
- **Warnings** the story rejects are left out, as in the fears analysis. Endorsed only, central only: in the tables, same picture.
- **Books.** Median year of each period, per million words; 2020-22 is set against the screen's 2020 on. Periods before 1970 are merged on screen,
  so they are drawn but not correlated.
- **People or not.** The catalogue tag does not say who is cloned. Claude read the sentences on cloning of 395 entries, without titles or years
  (`human_cloning.csv`: 323 people, 62 not, 10 unclear, counted as not). One reader. Of the 138 coded works that both this reading and the fact coding
  decide, they agree on 128.
- **Intervals** are Wilson's and treat the works as a random sample. The catalogue is not one, so they show only how little few works can say.

## Catalogue and coded works

- **The sample is fair.** Weighted for the draws (which took eugenics and nature-nurture entries more often), the coded works have the
  catalogue tags as often as the catalogue does: engineering 37% against 36%, testing 5 and 6, cloning 21 and 20, eugenics 8 and 7.
- **The tags are not the same.** The coders give genetic engineering to 55% of the works, the catalogue to 37% of the same ones.
  Levels must not be compared between the two, and their recent trends differ too (figure, panel B).
- **106 entries were kept out of every draw**, because the coder sheets or the theory name them or they were trial works: *Gattaca*, *Jurassic Park*,
  *The Boys from Brazil*, *The Island*... They include 24 of the 323 that clone people and 14 of the 117 on eugenics. The warnings here are those of genetics fiction without
  many of its best-known titles.
- **Early years are thin:** 7 coded works before 1960, 15 in the 1960s, 16 to 29 in each five years to 1994.
- Leaving out series, or keeping only works where the scope check found genetics central, does not change the conditional shares in a
  consistent direction (`conditional_sensitivity.csv`).

## Limits

- **"Share of genetics works" is not presence in cinema.** If one topic grows, the others' shares fall. The IMDb rate avoids this, but IMDb
  covers recent and non-English titles far better, and our catalogue was found largely through subtitles and genetics words.
- Books are American or English, the screen works come from anywhere.
- Ngram counts words in published books, technical ones included. It does not measure opinion, approval or fear.
- Tags, summaries and warnings are coded by AI agents; the catalogue tags have not been reviewed by the curator.
- Many comparisons were made (topics, corpora, measures, vocabularies). A single high correlation among them means little.

## What the manuscript can say

**Safe**
- Genetic engineering became a main subject of genetics fiction around 1980, in the years when it was also growing in US books.
- Fiction about cloning people was already there in the 1970s, before the public debate that followed Dolly.
- Interest does not always move together: books return to eugenics while its share of genetics fiction falls.
- We found no sign that stories about genetic engineering or cloning became more, or less, likely to carry the topic's own warning. What changed is how
  many stories took up each subject.

**With its caveat in the same sentence**
- Genetic testing grew in both (a common trend, from few works).
- The match for engineering depends on which words are counted.

**Not supported**
- That books influence the screen, or the screen books, or that either comes first.
- That warnings follow public concern, or that fear of genetics grew or fell.
- That the chance of a warning is *constant*: differences of 10 to 20 points would go unseen.
- Any general claim that screen fiction mirrors the public debate.

Suggested wording: "Screen fiction and books share some of their moments of attention to genetics, most clearly for genetic engineering, but not all.
Which subjects fiction takes up changes over time; how often it warns about them, as far as we can tell, does not."

## Files

- `figure_main.svg` (four topics, from 1960), `figure_supplement.svg` (eight topics, from 1900, with the IMDb rate). Text is editable.
- `books_by_period.csv` (A, B), `screen_by_period.csv` and `screen_by_broad_period.csv` (C, D, E: count, denominator, share, interval,
  weighted share), `screen_per_imdb_titles.csv`, `cloning_people_or_not.csv`.
- `correlations.csv`, `correlation_variants.csv` (IMDb rate, other period boundaries), `own_and_other_topics.csv`, `lags.csv`, `timing.csv`, `decomposition.csv`.
  `low_` and `high_from_few_works`: the correlation when the screen shares are redrawn from their counts (seed 20261228).
- `warning_specificity.csv`, `tied_warnings.csv`, `catalogue_and_coded.csv`, `conditional_sensitivity.csv`.
- By hand or collected: `mapping.csv`, `human_cloning.csv`, `words_alternative.csv`, `imdb_fiction_by_year.csv` (films, TV films and series in
  `cache/imdb/title.basics.tsv.gz`, without adult, documentary, news, talk, reality and game titles or titles without genre).

Run: `make_human_cloning.py`, `fetch_words.py`, `analysis.py`, `figures.py`, each with `uv run`. `analysis.py` stops if its counts differ from
v1's topic and warning counts. The main counts were also recounted with separate code, with no difference.
