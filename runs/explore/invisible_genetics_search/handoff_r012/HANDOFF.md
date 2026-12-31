# From R011 to R012: final handoff

2026-12-31. For the session that runs R012. **Not for coders:** it names the question, the groups and the queries.
Definitions are R010's (`runs/explore/everyday_genetics/`: `handoff.csv`, `addendum_01/`, `clarification_02/`). R012's files were not changed.

## 1. What R012 can and cannot be
**R012 is a feasibility pilot.** It tests whether the method works and whether a difference is very large.

- **The added applications cannot be used to estimate how often established uses of genetics appear on screen.** They were added *because* the archive holds enough of
  them, after the counts were known. The original six were chosen without film data; what the archive holds of them is a result in itself.
- No absence, prevalence or trend can be inferred. The archive is what somebody subtitled in English, and dialogue misses what is only shown.
- **No substitution after the draw.** An application that fails is reported as failed.

## 2. Three groups, never merged
Series open to R012: in its unread half, released from R010's `eligible_from` on, without R002's works and the reserved ones,
**nor any other episode of their series**. A film counts as a series of one. Series used elsewhere in the project's own corpus are not left out (5 open ones for police DNA, 1 for
insulin). Some series stand on both sides of a setting, with different episodes (6 for insulin). Use each series once in a setting.

| Group | Application | Found, any year | Open | Open in `candidates.csv` | Works to draw |
|---|---|---|---|---|---|
| **Original** | Sheep bred against scrapie | 0 | 0 | 0 | none: **unavailable** |
| | Lager yeast | 10 | 0 | 0 | none: **unavailable** (with the addendum's date 10, of which about 1 on beer) |
| | Food germs typed | 3 | 2 | 2 | none: **cannot reach 3** |
| | Hepatitis B vaccine | 10 | 7 | 7 | all 7: **attempt** |
| | Newborn screening | 3 | 3 | 3 | all 3: **attempt** |
| **Addition** | Human insulin | 370 | 246 | 75 | 4 |
| | Livestock breeding | 117 | 26 | 7 | **10, already drawn** (section 3) |
| | Marrow and stem-cell donors | 45 | 26 | 12 | 4 |
| | Prenatal chromosome tests | 45 | 28 | 28 | 4 |
| **Forensic control** | Police DNA | 1,409 | 1,030 | 103 | 4 |

- **Analyse and report the three groups apart.** The main figure may average the additions only. Originals that reach 3 confirmed works on each side are shown beside
  it, not inside. The control never enters an average.
- An attempt that does not reach 3 is reported with its count and no share.
- R010's pilot said police DNA was one of the six originals. It is here as control only, as R012's draft decided earlier.
- Kinship and hybrid maize stay outside: R012 keeps the first apart, and the second is R010's benchmark.
- The non-genetic comparison has enough open series for every setting that is drawn (35 to 107; `availability.csv`).

## 3. The livestock draw
The candidates were capped at 40 titles for each cell, format and period, and livestock shares the farm cell with crops and modified crops. So only 7 open series are there.
**This is a change to the frozen handoff, approved by the curator on 2026-12-31.** `candidates.csv` itself is unchanged.

- **Pool:** every open series in the frozen `selection.csv` found by one of four livestock queries in plain words: 26 series, 26 titles. Left out: breeding as a mere trade,
  and the query that needs a genetic word.
- **Draw:** series in random order by the project's seeded hash, one title of each at random, the first 10. **Probability of each title: 10/26 = 0.385** (every series has one title in the pool).
- **Why 10 and not 4:** about 4 in 10 livestock passages were right in the earlier reading. Four works would give 3 right ones less than one time in five; ten, about
  five times in six. That share rests on 10 passages (17-69%), so it can still fail. Two reasons for caution: none of those 10 came from the insemination query, which found 9 of the
  26 series and 3 of the 10 drawn; and only 1 of the 3 passages from 2017 on was right. At one in three, the chance falls to about seven in ten.
- `livestock_draw.csv` is the list to use. `livestock_draw_key.csv` has the pool, the queries and the probabilities. The 16 not drawn are **not** a reserve.
- Three of the 10 are also farm candidates (column `also_candidate`). Take them once, under livestock. The farm comparisons still come from `candidates.csv`.
- The name is R010's, "dairy cattle with selected bulls", but its definition says livestock. Report it as **livestock breeding**.
- Nobody in R011 has read these works.

For the others, R012 draws from `candidates.csv` as planned. **R012 draws series, so it needs the probability of the series,** in `series_probability.csv`: the chance that at least one of its
open titles became a candidate. The key gives the probability of each title, which is much too low for a series with many titles. Take one candidate for each series, and multiply the
series' probability by R012's own. The cell outside every setting has no probability there, since R012 does not weight it.

## 4. How each work was found decides what can be asked
**A work found through a word cannot tell whether that word is used.** Details by query in `query_words.csv`.

| Found | Applications | Terminology can be |
|---|---|---|
| **Without any genetic or breeding word** | insulin, marrow donors, prenatal tests, hepatitis B, food germs, scrapie; livestock through insemination | an outcome |
| **Partly through such words** | newborn screening ("PKU" in some patterns), lager yeast ("strain" in some patterns) | an outcome only if the works found by those words are marked |
| **Through breeding words** ("crossbred", "breeding stock", "bloodlines") | livestock, the other three queries: 7 of the 10 drawn | **not an outcome** for `breeding_term`; `genetic_term` stays free |
| **Requires a genetic word** ("DNA") | police DNA | **not an outcome.** It is a control for the readers, not for visibility |

- `yes` in `genetic_word_required` means the word DNA, gene or similar. Breeding words are marked apart, because R010 gives them their own value.
- For police uses found without needing "DNA", there is the query on compared traces: 142 open series, 18 in the candidates. Its words do not show whether DNA was
  used, and only 4 of 10 were right. It is offered, not recommended.
- The hint "genetic word near" in the key is not terminology, and says nothing of mechanism or attribution.

## 5. Three levels of evidence for the genetic contribution
Record all three, in separate fields. **None is derived from another.**

| | Question | Who answers | Values |
|---|---|---|---|
| **A. Observed** | is the product or practice there? | readers, from the work | present, absent, indeterminate |
| **B. Plausible from outside** | would it have rested on genetics at that time and place? | the session, afterwards, from R010's dates, place and adoption share; never the readers | plausible, not plausible, undetermined, with the source |
| **C. Established by the work** | does the work itself convey the genetic step? | readers | clarification 02's `mechanism_recognised` |

Rules:
1. **Inclusion rests on A alone.** Never require C: whether genetics is recognised is the question.
2. **A date alone never makes B plausible.** It takes the time *and* place of the story, the share that R010 gives for that place, and no sign in the work of another origin. If the
   story's time or place is unknown, B is undetermined. The release year only opens a work to the draw.
3. **B never becomes C,** and is written as "plausible", not as "is". Today's insulin is plausibly recombinant; a film that shows an injection has not shown it.
4. Terminology and attribution are recorded beside C, not as part of it.
5. This replaces `outside_history` in R012's draft, which was plausible by dates and place only.

**Where the levels cannot be told apart satisfactorily:**

| Application | Problem | What to do |
|---|---|---|
| Insulin | none: all three separate well | the clearest case |
| Marrow donors | A is weak when only "a match" is said; blood group is not R010's application | record the kind of match; B undetermined if none is given |
| Prenatal tests | the sampling is seen, but not always what was looked for | B plausible for R010's use; C if chromosomes or an inherited condition are mentioned |
| **Livestock breeding** | **A and C nearly coincide:** choosing parents for a trait *is* the genetic step | compare only terminology and attribution; do not read its high C as visibility |
| **Police DNA** | **A depends on the word "DNA",** so presence brings terminology with it | control only |
| **Hepatitis B** | the type is rarely said, and vaccines from plasma existed: **A and B are both uncertain** | count "hepatitis, type not said" apart; few works will have a firm B |
| **Newborn screening** | the panel also looks for conditions mostly not inherited; the disease is seldom named | B plausible for the programme, undetermined for the case |
| **Food germs** | "the same strain" does not say how it was typed: **A is undetermined** | not drawn |
| **Lager yeast** | R010's date for wide use of chosen strains is inferred: **B is weak** | not drawn |
| Scrapie | as livestock | no works |

## 6. Relation to the genetic step: four categories
Adopted by the curator. **1** product used · **2** genetic information used as a means · **3a** inherited characteristics selected or transformed · **3b** inherited characteristics
investigated. Coded by scene, several allowed. **Not a scale:** no order, no mean.

- It is what is *done*, not what is *told*. A breeder may be in 3a with nobody mentioning heredity.
- In my trial on 32 passages, **12 could not be placed reliably (38%)**. Three rules would settle 8 of them (`../phase_b/distance_test.md`); they are proposed, not adopted.
- Expected here: insulin 1; marrow 2; police 2; prenatal 3b; livestock 3a. **Each addition has its own category, so category and application cannot be told apart** in this pilot. It can
  describe them, not compare categories.

## 7. What R012 must change before freezing
From R010's clarification 02, unless marked:
1. **Replace `basis`** by mechanism, terminology and attribution, each from its own evidence. `credit` becomes attribution.
2. **Record the words of the work,** with the tags for classification, title and unlisted words. The coder's words never count.
3. **Ask parallel questions of the non-genetic practices,** or the main comparison cannot be made.
4. **Redefine the main comparison,** since "names the science" is no longer one variable, and say whether `breeding_term` counts. *(Curator.)*
5. A synopsis can support mechanism or presence, never terminology or attribution, and never a `no`.
6. *(R011)* Add levels A, B and C, and the four categories.
7. *(R011)* **Its rule "70% of the works found do show the practice" will probably fail for livestock and hepatitis B** (about 40% each). Decide before reading whether it applies to each
   application or to all together. *(Curator.)*
8. *(R011)* With the four additions there are **exactly 4 settings, the minimum.** If one falls below 3 works on a side, the draft says to stop.
9. *(R011)* The unit is the work, the evidence is the scene. Give R010's four points still open to the curator: the title "geneticist", breeding words, "DNA laboratory", products "made by bacteria".

## 8. How far the search can be trusted
- Blind validation: the activity searched for was there in 32 of 42 passages (76%, 62-87%). At most 20 of the 42 met R010's definition, by my own count. **Never
  quote the first figure as "genetics is shown".** No blind figure exists for newborn screening, food germs, tumour tests, carrier tests, inherited cancer risk or milk hormone.
- "About right" shares in this file come from a non-blind reading of 2 to 10 passages for each application.
- Only words were searched. What the search misses was not measured.
- Release year stands for the date of the story in every count here.
- **The weights stand for the 94,943 titles of R012's own half,** before dates and exclusions. Not for the full archive, nor for the 188,550 titles of the two halves together.

## 9. Files
| File | What it is |
|---|---|
| `../candidates.csv`, `../candidates_key.csv` | the frozen candidates and their key; unchanged |
| `livestock_draw.csv`, `livestock_draw_key.csv` | the additional draw |
| `availability.csv` | the counts of section 2 |
| `query_words.csv` | what each query's words fix in advance |
| `series_probability.csv` | chance that each open series is among the candidates. **A key too:** it names settings and sides |
| `CHECKSUMS.txt` | checksums of these files; check from the folder above |
| `../phase_b/r012_fallback.md` | how the additions were chosen, and each reserve passed over |

The keys must not reach a coder: they give the group, the setting and the query.
