# New technologies, old fears?

Exploration of 2026-12-28. Question: does technological progress change what genetics fiction fears, or only give it new
ways of imagining old fears? Not reviewed or promoted (see `../README.md`). Nothing in v1 or the manuscript was changed.
**Not for finders or coders:** it states the hypotheses about assisted reproduction.

## Answer

1. **Do the technologies change more than the dangers? Probably, but modestly, and not on every comparison.** From decade to
   decade since the 1970s the technologies change detectably and the dangers do not. The difference itself is borderline, and
   it is small or absent when only two long periods are compared, or from 1990 on.
2. **Old fears in new vehicles: supported in part.** All twelve dangers were on screen before 1980. But so were eleven of the
   twelve technologies: screen fiction had already imagined nearly all of them, so "new technology" is a weak contrast here.
3. **Fears migrating from a familiar technology to a newer one: not supported.** Concerns follow the technology closely and
   stay with it. New vehicles are added to old ones more often than they replace them.
4. **Some fears did grow:** judging people by their biology, and family ties undone. "The dangers never change" is wrong.
5. **IVF: cannot be answered yet.** The genetics corpus is unfit for it. An independent sample exists and is not coded.

## What was compared

560 fully coded works of v1 (batches to 6). Batch 7 (99 works, 1990 on, coded with the later shared rules) was kept as a
separate check. Both classifications were written before any trend of this analysis was looked at; the trends of four topics
were already known from `../attention_and_warnings/`, so this was not fully blind.

- **Technologies** (`technologies.csv`): 12, from the coded acts, not from tags. A work can have several. "Method not named"
  (17% of works from 1980 on) is counted and not drawn.
- **Dangers** (`concerns.csv`): 27 of the 28 warnings of the sheet in 12 groups; "fear turned on science" is too rare and is
  only in the tables. Warnings a story shows to be unfounded are left out.
- **Links:** each warning lists the acts behind it, so it is tied to the technology of those acts, or of the acts that caused
  them. No technology was found for 9% of the warnings. Nothing is attributed to a technology just for being in the same work.
- **Amount of change:** F_ST between periods (Hudson), over yes/no categories: the share of the variation among works that lies
  between periods, less what the sample sizes alone give. It allows overlapping categories. Intervals: 1000 bootstraps of
  works. Chance: years shuffled among works.

## Audit: what the coding can and cannot tell

| Asked | State |
|---|---|
| Breeding, mutagenesis, engineering, cloning, genetic tests, DNA identification, made germs | reliable, from the acts |
| Insemination against IVF | **not separable** in the genetics coding; ordinary IVF is outside the corpus by its scope |
| Genome editing | **not separable** from older engineering; the words appear in 12% of the works of the 2020s (`word:` rows) |
| Artificial gestation | **not coded**; words found in 8 works, a lower bound |
| Embryo selection | coded, 14 works: too few for any trend |
| Eugenics | a programme using several methods, so not drawn as a technology |
| Irreversible or inherited harm; deciding another's destiny | **no warning of its own** (`not_measured.csv`) |
| Natural mutation, heredity, evolution | mechanisms, not technologies |

Circularity: nine warnings name or imply a technology (copies with no self, germs as weapons...). They are marked in
`concerns.csv`, and the comparison was repeated without them. The groups "powers too dangerous", "made normal" and "a superior
kind" are interpretive. The list of warnings was written for the whole corpus: a danger peculiar to one period could be
hidden inside a broad warning. The warnings outside the list (33 works) show no rise with time.

## 1. How much each set changes (`figure_main.svg`, `change_variants.csv`)

| Comparison | Technologies | Dangers | Difference (95%) |
|---|---|---|---|
| **Decades from 1970 (538 works)** | 0.017 | 0.004 | 0.013 (-0.002 to 0.029) |
| Goods harmed instead of dangers | 0.017 | -0.001 | 0.018 (0.003 to 0.035) |
| Weighted by the draws | 0.018 | 0.001 | 0.017 (0.001 to 0.034) |
| Without series | 0.017 | -0.002 | 0.019 (0.001 to 0.038) |
| Films only | 0.020 | -0.001 | 0.021 (-0.003 to 0.044) |
| Genetics central | 0.021 | 0.008 | 0.014 (-0.012 to 0.042) |
| Tensions staged instead of dangers | 0.017 | 0.013 | 0.004 (-0.016 to 0.024) |
| Decades from 1980 | 0.007 | -0.001 | 0.007 (-0.004 to 0.019) |
| Decades from 1990 | 0.003 | 0.000 | 0.003 (-0.009 to 0.014) |
| 1970–89 against 2010 on | 0.013 | 0.006 | 0.007 (-0.010 to 0.026) |
| 1970–99 against 2000 on | 0.003 | **0.005** | **-0.002** (-0.011 to 0.007) |
| Batch 7 alone (99 works) | 0.037 | -0.005 | 0.042 (-0.020 to 0.102) |

- In points: a technology typically differs by 6.6 between two decades, a danger by 3.5.
- **All these changes are small.** Under 2% of the variation among works is between decades.
- Most of the technologies' change is between the 1970s and the 1980s–90s: engineering of people (18% to 47%) and DNA
  identification (3% to 20%). The catalogue's own tags (1269 works) agree: 0.019 from 1970, 0.010 from 1980, 0.006 from 1990.
- **Not finding a change in the dangers is not proof of stability.** Shuffled years alone give up to 4 points between
  decades. Of the 12 dangers, only 5 can be said to have changed by less than 15 points between 1970–89 and 2010 on.

**Is it only that dangers are broader categories?** Mostly not (`granularity_checks.csv`). The same warnings thrown at random
into 12 groups change less than the technologies in every one of 1000 draws. With both sets merged at random into 3 to 8 groups,
the dangers change less in 94 to 100% of draws. But when each technology is paired with a warning of the same frequency, the
difference shrinks to 0.010 and its interval includes 0 (-0.005 to 0.027).

## 2. Which dangers did change (`change_by_category.csv`)

1970–89 against 2010 on, in points: judging and sorting people +12 (5 to 20), parenthood and family +10 (2 to 17). Among single
warnings: family ties confused +10, labelled born bad +7, and "bred to serve the powerful" -11 (15% to 4%). None survives the
correction for many comparisons (all q above 0.10), nor do most technologies: only engineering of people and DNA identification.

**New fears?** Before 1980, in only 62 works, all 12 dangers and 25 of the 28 warnings are present; the three missing are
weapons aimed by genes, altered food and confused family ties, all first seen in 1984. As many works from 2000 on show 27.
Of the technologies only embryo selection is missing (`novelty.csv`, `first_appearances.csv`).

## 3. Do fears migrate? (`figure_supplement.svg`)

- **A danger belongs to its technology far more than to its decade.** Among the 168 works with one technology, F_ST of the dangers
  is 0.19 between technologies and -0.01 between decades; 0.15 without the warnings that name a technology.
- **Holding the technologies constant, no change of the dangers is left** (0 points; up to 2.2). The little they move is what the
  mix of technologies would bring. Migration would show the opposite: links loosening to keep the dangers constant.
- **No single link has a dependable trend:** of 103 technology–danger pairs none passes the correction for many comparisons, and
  in batch 7 only 36% of the 59 pairs that can be compared move in the same direction.

Cases, for and against:

| Case | Reading |
|---|---|
| Life made into a weapon: germs 73% of its works before 1980 (15 works), 43% from 2010; engineered people 0% then, 39% in 1980–99, 33% from 2010 | **an old fear gains a vehicle**; coexistence, since germs remain first |
| Judging people: breeding 45% then 20%; genetic tests 9% then 39% (1980–99, only 11 works, against 2010 on) | **closest to substitution**; not beyond chance (q = 0.6) |
| Hatred of the different: engineered people 63% then 21% | the only change beyond chance (q = 0.02), but it **scatters** over many technologies and no heir appears |
| Losing one's humanity: cloning 34% then 37%, engineering 34% then 30% | **against**: same vehicles throughout |
| Bodies without consent; danger hidden; family undone | **against**: no change of vehicle detected |
| Made germs: 1.7 dangers per work in 1980–99, 2.8 from 2010 | **against normalisation**: an old technology gathers fears |
| Assisted reproduction: 3.2 dangers per work, then 2.1 | **for normalisation**, but 53 works chosen for their genetics |

Of 33 trends in how each technology is shown (`ageing.csv`) three leave out 0, about what chance gives. No technology is
clearly shown less negatively as it ages; breeding is shown more negatively.

## 4. IVF, cloning and normalisation: feasibility

**The genetics corpus cannot be used.** It leaves out ordinary IVF, so an IVF story enters only when something genetic, often
sinister, is added. Any "decline of fear" in it would be a product of the selection.

**An independent sample exists**: `runs/medical/reproduction/`, chosen by technique and never by outcome: all works found before
1990 and 150 at random from 1990 on, without surrogacy or clones. 199 works have evidence files; nearly all await coding.

| Period | Works | IVF or embryo transfer | Insemination, donors | Sci-fi or horror, of those with known genre |
|---|---|---|---|---|
| to 1977 | 21 | **1** | 18 | 8 of 17 |
| 1978–89 | 26 | 7 | 19 | 5 of 15 |
| 1990–2009 | 49 | 15 | 40 | 5 of 37 |
| 2010 on | 103 | 48 | 77 | 10 of 84 |

- **The hypothesis as worded cannot be tested:** there was hardly any IVF on screen to fear before 1978. Before Louise Brown,
  laboratory reproduction on screen was insemination. The testable version is about assisted reproduction as a whole.
- The move from science fiction and horror to drama and comedy agrees with the hypothesis. But five of the eight early
  ones are versions of one novel, *Alraune*; without them it is 3 of 12, and the fall comes after 1990, not in 1978.
- Genre is not acceptance, and the early search is known to be incomplete (about 30 works before 1978 in all).
- Human cloning did not replace IVF: it is already in 35% of the genetics works of the 1970s.

**Proposal** (needs the curator's decision; no new search needed to start):
1. Code the 199 works with the shared rules, as already planned, by coders who do not know this hypothesis.
2. Add one question, of several answers: what is the conflict about? Legitimacy of the technique; access or cost; failure of the
   treatment; who the parents are; donor or origin; deceit or misuse; social control; none, the technique is routine.
3. Record the technique (the shared sheets have a field), whether it is treatment or control, and central or background.
4. For routine use, a second sample is needed: this one has only works *driven* by the technique, so it cannot see IVF becoming
   a detail. Draw about 100 at random from the 1,143 titles where it is a secondary strand.
5. Do not fix 1978 as the break: compare the breaks from 1970 to 2000 and show them all.

With 21 and 26 works on each side of 1978, only differences of about 40 points could be detected.

**Opinion surveys that exist** (found by a web search; the originals must be read before citing):
[Gallup, August 1978](https://news.gallup.com/poll/8983/gallup-brain-birth-vitro-fertilization.aspx): 60% in favour, 28%
opposed, days after the first birth. [Australia, 14 Morgan polls 1981–2001](https://www.mja.com.au/journal/2003/179/10/community-attitudes-assisted-reproductive-technology-20-year-trend):
approval from 77% to about 86%. [Pew, 2013](https://www.pewresearch.org/religion/2013/08/15/new-survey-analysis-on-morality-of-abortion-stem-cell-research-and-ivf/):
12% morally wrong. A Harris poll of 1969 is often quoted for early rejection, only second-hand here. So majority support was there
almost from the start, which does not fit a simple story of fear first and acceptance later.

## 5. *Brave New World* as a case study: feasible, small, worth doing

Three adaptations (1980, 1998, 2020), all with dossiers and some dialogue; none coded, as the coder sheets name the work.
First look, by the session, from the dialogue and dossiers. The novel's side is from general knowledge.

| Mechanism | 1980 | 1998 | 2020 (dialogue incomplete, probably one episode) |
|---|---|---|---|
| Hatchery | shown at length: bags, assembly line, alcohol | opens the film as DNA "matched" and an egg fertilised | in the dossier: embryos in tubes |
| Embryo multiplication, cloning | "Computo-Clone Bokanovski-batches", sixty identical | **not in the dialogue** | Epsilon clones |
| Genes | added: "DNA genetic scan", mutations | **central**: "genetically designed"; "Genetics can't tell you who you are" | in the dossier: modified embryos |
| Conditioning, soma | both, constantly | both; "re-engineering" as punishment | both |
| New | – | – | **an artificial intelligence, Indra, that links and watches everyone** |

- **Direct evidence:** castes, conditioning and soma are in all three. The biological means is renamed with the science of its day.
- **Interpretation:** the fear (people made to fit) persists while its means are updated, and by 2020 a non-genetic one is added.
  This fits hypothesis 2, but in an adaptation the plot is inherited, so persistence is partly built in. It illustrates; it does not test.
- **Needed:** the whole of the 2020 dialogue and a viewing of the three. Days, not weeks. No large collection is worth it.

## 6. Books

Peaks of the topics' words in US books (v1's Ngram table): eugenics 1912, test-tube babies 1987, genetic engineering
1984, human cloning 2001, genetic testing still rising in 2020. Screen fiction often comes earlier than the
books' peak (human cloning is in 35% of the works of the 1970s), which again weakens the idea of fear following a new
technology. These are measures of attention, never of acceptance or fear.

## For the manuscript

**Can be said**
- "Since the 1970s the technologies of genetics fiction have changed somewhat more from decade to decade than the dangers it
  attaches to them, though both changes are small."
- "The dangers were nearly all on screen before 1980; so were the technologies."
- "Each technology carries its own dangers, and these links are much stronger than any change with time."
- "New technologies joined older ones as carriers of an old fear, as engineered people joined germs in stories of living weapons."

**Cannot be said**
- That fears are constant, or that fiction only repeats old fears: some grew, and changes of under about 10 points go unseen.
- That fears moved from one technology to the next, or that familiar technologies lose theirs.
- Anything about IVF from the genetics corpus; or that fiction shows what the public feared.

**Recommendation:** use the main figure, if at all, as a supplement with the sentence above. The stronger finding, that dangers
belong to technologies and not to decades, was not the question asked and deserves its own confirmation.

## Limits

- The corpus was chosen for being about genetics, so the technologies are also what selected it, and its words changed with time.
- Few early works: 22 before 1970, 40 in the 1970s. The result leans on the 1970s.
- 85 works named in the coder sheets, some of them famous, were never drawn.
- Series are dated by their first year. Genre was not modelled; only films, no series, and centrality were tried.
- 28 comparisons are in `change_variants.csv`, not independent of each other; they are all given.
- The scripts read `works/codings/` for the links between acts, which v1's tables lack (against the folder's convention); they
  stop if the warnings differ from v1's.
- No code review yet (due before any promotion).

## Files

Run in order: `prepare.py`, `analysis.py` (about 20 s), `ivf_feasibility.py`, `figures.py`.
By hand: `technologies.csv`, `concerns.csv`, `not_measured.csv`. Per work: `works_table.csv`, `works_long.csv`, `links.csv`.
Counts and denominators: `shares_by_period.csv`, `associations.csv`. Change: `change_variants.csv`, `change_by_category.csv`,
`granularity_checks.csv`, `mix_and_ranks.csv`, `catalogue_check.csv`, `novelty.csv`, `first_appearances.csv`.
Links: `technology_or_decade.csv`, `concerns_given_technologies.csv`, `association_trends.csv`, `vehicles.csv`,
`profile_change.csv`, `ageing.csv`. IVF: `ivf_sample.csv`, `ivf_by_period.csv`.
