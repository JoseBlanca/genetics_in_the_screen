# Harmful uses without genetic words: is a symmetrical search possible?

Proposal only, 2026-12-31. No coding study was launched. The figures come from a computer search of draft queries
(`harm_queries_draft.toml`) on the 23,557 usable titles already seen in Phase A. Nobody has checked their precision.

## The question
Does fiction name genetics more often when it shows a harmful use than when it shows a useful or routine one?

## The trap
If harmful cases are found by "clone", "mutant" or "genetic experiment", they name genetics by construction. In the
draft, the queries that need such words found 208 titles, and 168 of those were found by no other harmful query. A
collection built that way would answer the question before anyone read a scene. The project's catalogue has the same
problem, so it cannot supply the harmful side.

## Strategy
1. **Search by what is done, not by its science.** Both sides use only plain words. "Clone", "mutant", "GM" and the
   like are kept in a separate group, outside the comparison, on both sides.
2. **Same three levels.** Product: a creature on the loose, a biological weapon. Application: someone made or altered
   a living being on purpose. Named: decided by a reader, not by the search.
3. **Two steps for the reader, in this order, by different people.** First, without knowing the question: does the
   story show a living being made or altered through its inheritance? The rule must be answerable from what is done
   ("bred", "grown from a cell", "crossed two species"), or the case is "cannot tell". Second: is genetics named?
4. **Keep "cannot tell" on both sides.** A super-soldier serum may be chemistry; a hospital "match" may be blood
   group. The share of such cases is a result: it shows how much each side leaves open.
5. **Match what drives naming by itself:** period, film or episode, how central the use is (a line or the plot), and
   whether a scientist or doctor speaks. Compare within those groups.
6. **A third group on each side that has no genetics:** machines and nuclear threats for the harmful side, scans
   and dialysis for the useful one. If threats of every kind are explained more, the difference is about threats.
7. **One list of uses, fixed before the search,** with real uses (forced sterilisation, engineered germs) apart from
   those that did not exist when the work was made.

## What the draft search found
| Harmful use, plain words only | Titles | Genetic word within 6 lines | Genetic word anywhere |
|---|---|---|---|
| Creature made or crossed | 33 | 5 | 18 |
| Creature on the loose | 1 | 0 | 1 |
| Designed soldier | 17 | 1 | 5 |
| Experiments on people | 140 | 8 | 55 |
| Engineered disease | 23 | 7 | 16 |
| Biological weapon | 51 | 3 | 20 |
| Control of births | 47 | 0 | 12 |
| Enhanced body | 12 | 6 | 8 |
| *Comparison: machines and nuclear threats* | 313 | 7 | 52 |

298 titles in all have a plain-word harmful hit. So the cases exist: over the whole archive there would be thousands.
**These are not rates of naming.** Many hits are wrong: computer viruses, "lab rat" as a joke, "master race" as an insult.

## Limits
- **The two sides are not equally easy to find.** Everyday uses have fixed terms (insulin, amniocentesis). Invented
  threats do not, so the search finds those that are explained in words, which are also likelier to name genetics.
  This pushes towards the expected answer. It is the main weakness.
- **What counts as genetic is less clear on the harmful side.** Radiation, serums and magic do the same work in the
  story. A strict rule leaves few cases, a loose one mixes sciences.
- **Fiction must explain what does not exist.** Nobody needs to be told what insulin is. Harm and novelty go
  together. The fair test is new or invented uses against new or invented uses, harmful against useful. Useful
  invented ones may be too few.
- **Words only.** A creature seen in a tank and never spoken of is missed.
- **Harm is a judgement about the story,** and must be made without knowing whether genetics is named.

## Recommendation
Possible, with one condition: first test on about 60 works whether readers agree on "altered through its
inheritance" without seeing genetic words. If they agree in under 80% of the cases, the comparison should not be
made. Of the six uses, engineered disease and made creatures are the best to start with. Control of births should be
split from forced sterilisation, which is a real practice and already has its own query.

# Same technology, useful and harmful: can the explanations be told apart?

**Correction, later the same day:** the coded order of acts is the order in the story's world, not in the telling, so it cannot show where a
technology is first explained. The 48 works were then examined: see `within_work_feasibility.md`.

Added on 2026-12-31 at the curator's request. It uses existing codings and the searches already made on Phase A's titles.
No new coding, no new search.

## Three explanations that predict the same overall difference
If fiction names genetics more often in harmful uses, there are at least three reasons why it might.

| Explanation | Why genetics would be named | What only it predicts |
|---|---|---|
| **Familiarity and maturity** | new technology is named, routine technology is not | naming falls with the years since the use became common, equally for useful and harmful uses |
| **Need to explain** | the audience cannot follow the story otherwise | naming is high for any unfamiliar or invented technology, also harmless and non-genetic ones, and gathers where the thing is first explained |
| **Moral attribution** | naming says who or what is to blame | with the same technology and the same novelty, naming is higher when it does harm, and gathers after the harm, in accusations and regrets |

The first two are close but not the same. Maturity is about the world: years since adoption. The need to explain
is about the audience and the story. Tissue typing is mature and still needs explaining; cloning people does not exist
and hardly needs it. All three can be at work at once, so the aim is to measure each one's share, not to pick a winner.

## What each comparison can rule out
| Comparison | Holds constant | Leaves open |
|---|---|---|
| Harmful against useful, any technology | nothing | all three |
| Same technology, different works | most of the maturity, if the years are matched too | need to explain: the harmful version is often the invented one |
| **Same technology, same work** | maturity, audience, writer, genre | order: what comes first gets explained, and the harm usually comes later |
| Same technology, same work, first mention set apart | the above and most of the explaining | whether the harm is what the plot is about |
| Invented non-genetic technology, useful and harmful | tells whether harm raises the naming of any science | nothing about genetics alone |

The same-work comparison is the strongest. It has a built-in bias that helps: explanation comes early and harm late, so
if genetics is named *more* in the later, harmful scenes, the need to explain is a poor account of it. If it is named less,
nothing follows, because the audience already knows.

## Do such cases exist?
**In the project's coded works, yes.** The 192 coded works include 185 with judged genetic acts:
- 101 have both an act the work endorses and one it condemns.
- **48 have both with the same kind of technique**: engineering 27, biological agents 12, cloning 9, genetic tests 9, inference
  from heredity 6, selection 3, others 4 (a work can be in several).

Two cautions. "Engineering" is broad: a gene therapy and a made creature share the label, so the number with truly the
same technology is lower. And "condemned" is the work's judgement of an act, not proof of a harmful result.
About a third of the genetic acts (649 of 2,020) have no judgement recorded and are left out.

**In the archive by plain words, hardly.** Of 23,557 titles, 331 have a useful main application and 298 a harmful use; only
11 have both. Most of those pairs are of unrelated things, such as a donor match and an experiment on people. The search
cannot supply same-work cases in useful numbers.

**Technologies with both sides,** by existing evidence:

| Technology | Useful | Harmful | Prospect |
|---|---|---|---|
| Altering genes or organisms | therapy, crops | creatures, soldiers | best for same work; must be split by what is altered |
| Working with microbes | vaccines, tracing an outbreak | engineered disease | good: often both in one plot, but the "cure" may only repair the harm |
| Genetic tests | diagnosis, a parent found | exclusion, exposure | good, and real, so not confused with invention; tests nearly always name themselves |
| Selective breeding | livestock, crops | breeding people | good for maturity: old and familiar on both sides |
| Cloning | rarely useful | usual | weak: the word names the technology by itself |
| Sterilisation | none | real and historical | no useful side |

## Could the data we already have separate the three?
**No.** They can show that a study is possible, not its answer.

| Needed | What exists | Enough? |
|---|---|---|
| Genetics named, act by act | not coded. The archive search sees a genetic word near a line, not an attribution | no |
| Works not chosen for naming genetics | the coded works entered *because* genetics is visible in them, so naming hardly varies between works | no between works; usable inside a work |
| Harm and useful result of the same technology | acts, techniques, purposes and judgements are coded | partly |
| Maturity | R010's dates for real uses. Nearly all are useful or routine; sterilisation is the only harmful one, so maturity and harm go together | no |
| Whether it is new or invented in the story | not coded | no |
| Where it is explained, and where blame is laid | order of acts is coded, and who argues against; explanation and accusation are not | partly |

So the existing data could **describe the order** inside the 48 works: does the endorsed act come before the condemned one?
That would show how far order and harm are tangled. They could not say why genetics is named.

## The smallest study that could
Proposal, not requested for now:
1. Start from the 48 works. By reading, keep those where the technology is really the same: perhaps half (a guess).
2. For each act: is genetics named in the scene, is it the first explanation, is the technology real or invented, is it
   new to the characters, and does anyone lay blame? The reader who marks naming must not see the judgement.
3. Compare within each work, with first explanations set apart.
4. Add invented **non-genetic** technology with useful and harmful sides (robots, artificial intelligence) as the control for harm.

**What it could show.** In 25 to 48 pairs, only the pairs that differ count. If 20 differ, the split must be 15 to 5 or
more uneven to be told from chance. So it can detect a strong effect, not a moderate one. It speaks only of works where
genetics is already visible: it could say *when* such works name genetics, never how often fiction leaves it unsaid.

## Recommendation
Do not claim that harm makes fiction name genetics; familiarity and the need to explain are not excluded, and present
data cannot exclude them. If the question is pursued, the same-work comparison should be the main one, and the comparison
of plain harmful against plain useful cases only descriptive.
