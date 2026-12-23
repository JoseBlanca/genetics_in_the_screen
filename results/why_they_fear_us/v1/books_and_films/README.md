# Topics of genetics in books and in films

Written by `code/analysis/topics_books_films.py`; do not edit. Its inputs are `../inputs/ngram.csv` (Google
Ngram, collected by `code/collect_ngram.py`) and `../inputs/population.csv`, a snapshot of every entry.

- Promoted from the exploration `runs/explore/public_interest/` as it was: the topics, their words, their film
  tags, the periods and the scaling are those of the plot approved there (the curator, 2026-12-23). The
  threshold of the dashed lines is guessed, not measured.
- Each line is scaled to its own highest period: the chart says when a topic was talked about, not how much.
- Books: the topic's words summed within each year, then the median year of every five (of the last three,
  2020-22: the corpora end in 2022), per million words; a median, because single years of Ngram hold glitches.
  The US books are all books, technical ones too; the fiction corpus is all English, not only US, and has some criticism.
- The words differ between the corpora, because novels do not use the debate's phrases, so part of a lead of
  fiction can come from the choice of words.
- Films and series: 1315 works from 1600 entries in scope, the draws' scope
  (left out: 16 documentaries, 263 with genetics only mentioned, 74 in no group of the site),
  counted as in `../themes/`: a series and its episodes are one work, dated by the earliest. A share is of our
  works of the period, not of all fiction. A work with several tags counts under each of its topics, so the
  shares do not add up.
- Film periods: before 1960 and the 1960s, merged as the works are few, then five years; 2020 on is one. A
  period sits at its middle, but `before 1960` at the median year of its works, which go back to the 1910s.
- Tags are AI-assigned, none reviewed by the curator, and fit some topics loosely: “donor conception” is not
  IVF, “gmo” includes engineered animals, “bioweapon” any pathogen or creature used as a weapon. The
  recombinant DNA debate has no tag.
- Early film points rest on few works, and so do some peaks, which set the scale of their whole line: the chart
  gives each peak's works beside its topic.
- Words with no series in Google (counted as 0): none.
- `topics_by_period.csv`: one row per topic, line and period. Plain counts.

## The words

| topic | US books | fiction books | film tag |
|---|---|---|---|
| Eugenics | eugenics, eugenic, race suicide, racial hygiene, sterilization of the unfit | eugenics, eugenic, race suicide | eugenics |
| Radiation and mutants | genetic effects of radiation, genetic damage, genetic hazards, radiation mutations | mutant, mutants | mutants |
| Germ weapons | biological warfare, germ warfare, biological weapons, bioweapons, bioweapon | germ warfare, biological warfare, biological weapon, biological weapons, bioweapon, bioweapons | bioweapon |
| Recombinant DNA debate | recombinant DNA research, recombinant DNA debate | recombinant DNA, gene splicing | not_applicable |
| Genetic engineering | genetic engineering, genetic manipulation | genetic engineering, genetically engineered, genetic manipulation | genetic_engineering |
| Test-tube babies | test tube baby, test tube babies, test-tube baby, test-tube babies, surrogate mother, surrogate motherhood | test tube baby, test tube babies, test-tube baby, test-tube babies, surrogate mother, surrogate motherhood | donor_conception |
| Cloning people | human cloning, human clone, human clones, cloned humans, cloning humans | cloning | cloning |
| Genetic testing | genetic testing, genetic screening, genetic discrimination, genetic privacy | genetic testing, genetic test, genetic screening | genetic_testing |
| GM food and crops | genetically modified food, genetically modified foods, genetically modified crops, genetically modified organisms, GM food, GM foods, GM crops, Frankenfood | genetically modified food, GMO, GMOs, GM food, GM crops | gmo |
