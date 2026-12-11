# Study stage 1: results (run 2026-12-11)

Stage 1 is the gate before stage 2 (`../HANDOFF.md`). Nine agents ran on the 22 validation works:
- coders A1–A3 and B1–B3 (facts, then judgements), each work coded once by an A and once by a B;
- tension analysts T1 and T2 on all 22 works;
- the adjudicator J1, after T1 and T2 had finished.

Nothing in the codebook, the tension sheet, the rulings or the computed rules was changed. `pilot/compute_tensions.py` ran unchanged, so this is its out-of-sample test.

Files:
- `comparison_tables.md` and `.json`: the stage 1 tables, made by `../compare.py`.
- `pilot_baseline_tables.md` and `.json`: the same script run on the pilot folders, with the revised rules' output (`pilot/computed_revised/`). These give the pilot figures under the current slot list and numbering. They match `pilot/comparison_tables.md` wherever the two measure the same thing.
- `computed/`: the frozen rules' output on the 44 stage 1 codings.

Below, each figure is set beside the pilot's, as **pilot → stage 1**.

## 0. Before reading

### Decisions taken before the run (curator, 2026-12-11)

- The validation set has 22 works. *Conviction* and *CSI* were dropped (forensics only, out of scope), and the series *Stargate SG-1* replaces the episode "Fragile Balance".
- **Validation works used as examples were left in the coding documents.**
  - `2_facts.md` cites *GATTACA* (3 times), *Lorenzo's Oil* and *The Island*.
  - `3_judgements.md` cites *GATTACA* and *The Island*.
  - `1_foundations.md` names them mainly in the list of validation works.

  These three works show no visible advantage: *GATTACA*'s action alignment is among the lowest (16 of 21/20), and all three derive the same portrayal for both coders, like 18 of the other 19. Three works are too few to detect a small effect.

### Conduct

- **Files.** All files are present (6 × 14–16 coder files, 3 × 22 tension files, 9 `feedback.md`), and every agent wrote its own `feedback.md`. All parse, with no JSON `null`.
- **Vocabulary.** No term outside the documents. The `adjudication` lists are well formed.
- **Minimum set.** There are two approximate gaps, against 0 listed in the pilot (A1 *The Fly* action 8; A3 *TMNT* action 14). The check reads "ends a story" as a life-harm outcome, so these may be false alarms.
- **Blindness.** I searched all nine transcripts' tool calls for paths. No coder opened the tension documents, `data/titles/`, `source_data/` or another agent's folder. No analyst opened the coding documents. J1 read only the sheet, the format, T1, T2 and the dossiers.
  - B1 once listed the names of the `stage1/` subfolders, without opening any.
  - This check covers paths written in tool calls. A script that built paths at run time would escape it.
- **Caveat** (as in the pilot): all nine agents are the same model reading the same dossiers. Their agreement measures how clear the codebook is to one type of reader.

## 1. Coder A against coder B: facts

### Units

The share matched is matched ÷ the mean of A and B.

| unit | pilot | stage 1 |
|---|---|---|
| concrete participants matched | 86% | 91% (238 of 253/270) |
| ideas, knowledge, practices matched | 62% | 69% (60 of 88/87) |
| actions aligned | 87% | 85% (293 of 352/339) |
| actions with the same act | 77% | 80% |
| relations, mean F1 per work | 0.67 | 0.71 |
| actions per work (mean) | 11.5 | 15.7 |

- Works are longer than in the pilot: *Rise* has 27/28 actions, *Splice* 23/20, *GATTACA* 21/20, *The Island* 21/17. Five coders report that the S8 target of about 15 cannot be met, because the never-drop list alone exceeds it in creation stories.
- Segmentation is still the main source of disagreement, but slightly less than in the pilot.

### The weak slots of the pilot (α, pilot → stage 1)

| slot | pilot | stage 1 | verdict |
|---|---|---|---|
| `affiliation` | 0.56 | **0.87** | fixed |
| `known_at_start` (relation) | 0.59 | **0.90** | fixed |
| `defies` | 0.63 | 0.70 | better, fair |
| `patients` | 0.52 | 0.64 | better, still poor |
| `instigator` | 0.61 | 0.60 | unchanged, poor |
| `practice_at_end` | 0.59 | 0.31 raw; **0.48** on the values | poor; not comparable with the pilot (see below) |

**Correction (after the first report).** Three figures above and below mostly measure conventions, not substance:
- **`practice_at_end`.** The raw α compares the lists with each coder's own participant ids for the practice ("PJ" against "TP"), which `compare.py` did not map. On the set of values, α is 0.48 (12 of 22 works identical); with the ids mapped, 0.45. The pilot's 0.59 is not comparable: most pilot codings used the older single-value format, and only 3 pairs had the list format. The remaining disagreement is real: which practices to list, and `abolished` against `contained` against `continues_*`.
- **`by_omission`.** All 15 disagreements are `no` against `not_applicable`. On yes against not-yes, α is 1.00: both coders coded `yes` in the same two actions.
- **`technique`.** Half the disagreements are `not_stated` against `not_applicable`. With the two merged, α is 0.75 (pilot 0.81).

`compare.py` now reports these variants too.

### Slots that fell below 0.65 in stage 1

| slot | pilot | stage 1 | likely cause |
|---|---|---|---|
| `by_omission` | 0.78 | 0.52 | only the sentinel `no` against `not_applicable` (α 1.00 on yes against not-yes). Withheld care is still ruled three ways (A1 and B1 both rank it first), but it caused no disagreement here. |
| `technique` | 0.81 | 0.62 | half the disagreements are `not_stated` against `not_applicable` (0.75 merged); the rest are non-genetic acts given a technique (`upbringing`, `inference`) by one coder only |
| `context.regime` | 0.71 | 0.46 | the values have no definitions (raised by two coders) |
| `relation.revealed_late` | 0.73 | 0.47 | rare (95% identical) |
| `participant.mind` | 0.82 | 0.63 | newborns, made beings, Stitch |
| `hybrid` | 0.62 | 0.25 | very few cases |

### Other changes

- **Better:**
  - `stance` 0.13 → 0.65, because there are more `argue` acts;
  - `act` 0.88 → 0.94, `agency` 0.79 → 0.87, `purpose` 0.65 → 0.74;
  - `motive`, `success` and `trait` 0.66 → 0.70;
  - `real_person` 0.76 → 0.94.
- **Worse:**
  - `narrative_role` 0.82 → 0.70;
  - `patient.consent` 0.76 → 0.69: parents deciding for their own children are `no_one`, because "the agent is never the proxy" (A1, A3);
  - `context.audience` 1.00 → 0.68.

The full table is in `comparison_tables.md` §2.

### Did the evidence change fill the portrayal traits and `method`? No.

The table counts concrete participants with a person's mind.

| measure | pilot A / B | stage 1 A / B |
|---|---|---|
| five portrayal traits filled | 1.2% / 1.8% | **0.7% / 1.2%** |
| `method` filled | 0 / 0 | **0 / 0** |
| `attitude_to_own_work` filled | 10% / 12% | 6% / 6% |
| `argue` acts (share of actions) | 7% / 6% | **10% / 12%** |
| `motive` `not_stated` | 44% / 40% | 43% / 41% |
| `purpose` `not_stated` | 22% / 21% | 16% / 14% |

- The rule that dialogue may be quoted roughly doubled the `argue` acts, but it did not reach the traits.
- The coders give the reason in their feedback (A2, A3, B1, B2, B3): the dossiers describe character as critics' labels ("brilliant but eccentric", "cold and transactional"), and the evidence rule excludes these as readings. Plot facts that show a trait are rare.
- So the traits and `method` cannot be filled from the current dossiers, whatever the coding rule. Either the dossiers must report character in the plot, or these slots should be dropped. Four coders list them as useless.

## 2. Coder A against coder B: judgements

| measure | pilot | stage 1 |
|---|---|---|
| element judgements, α (n) | 0.72 (275) | **0.86** (385) |
| identical | 80% | 91% |
| participants | 0.82 | 0.83 |
| actions | 0.67 | **0.88** |
| reversals (endorsed against condemned) | 7 | 4 |
| `fate_earned` | 0.72 | **0.92** |
| `scientist_ethics` | 0.82 (n 27) | 0.76 (n 34) |
| `science_valence` identical | 17 of 20 | 21 of 22 |
| `heredity_stance` identical | 18 of 20 | 22 of 22 |
| `overall_portrayal` identical | 18 of 20 | 21 of 22 |
| `identity_stance` identical | 20 of 20 | 22 of 22 |

The only split is *Lilo & Stitch* (A negative, B mixed). Reliability is now very high. But see §3: what the coders agree on is often not the work's view.

### Anchoring

- Judgement agreement (α 0.86) is now higher than agreement on most fact slots. The derived values are nearly identical.
- This fits two explanations, and this design cannot tell them apart:
  - judgements anchored on each coder's own facts;
  - a judgement rubric that, after the pilot's fixes, leaves little room.
- Three observations bear on it:
  - The coders say the judgement pass was "fast once the facts were coded" (A2, B1).
  - A3 says the derived portrayal "mostly depends on how the analyst gives directions to acts that are not genetic". So the analyst's choices matter, yet A and B made the same choices.
  - A and B agree with each other far more than either agrees with the site (§3).
- A clean test is cheap: give the 22 A fact codings to a fresh judgement analyst who never coded facts, and compare with A's own judgements. I have not run it.

## 3. Derived portrayal against the site

I read the site's values (`data/titles/`) after the run. 20 of the 22 have one: *Stargate SG-1* is `pending` and *Like Father, Like Son* `not_evaluated`. All 20 are AI-made and not reviewed.

| | pilot | stage 1 |
|---|---|---|
| A matches the site | 16 of 18 | **10 of 20** |
| B matches the site | 17 of 18 | **11 of 20** |

| work | site | A / B | what drives the coders' value (their feedback) |
|---|---|---|---|
| *Where Are My Children?* | positive | negative / negative | eugenic propaganda: `science_valence` positive, but hereditarian → negative |
| *The Black Stork* | positive | negative / negative | same |
| *Twins* | negative | mixed / mixed | "both signs in the tier → mixed": four −1 and one +1 |
| *Lilo & Stitch* | mixed | negative / mixed | capture of and damage to the product; the family comedy is lost in `identity_stance` |
| *28 Days Later* | negative | neutral / neutral | pathogen acts outside the thread; the activists' release `resists` |
| *Rightful Heir* | mixed | negative / negative | arguing against an identity idea counts −1 |
| *Home* | neutral | mixed / mixed | the endorsed forensic parentage test counts +1; inbreeding is no intervention |
| *Splice* | negative | mixed / mixed | the condemned cutting of Dren's stinger (damage to a product) counts +1 |
| *My Sister's Keeper* | mixed | negative / negative | the analyst's directions for non-genetic acts (the lawsuit, the donor's use) |
| *Rise of the Apes* | negative | mixed / mixed | the condemned killing of apes counts +1 |

- In the pilot the coders questioned the derivation; in stage 1 it fails visibly. The coders' own feedback (all six) names the same causes:
  1. A damage to a product counts −1, so a work that condemns cruelty to its creature scores *for* genetics (*Splice*, *Rise*, *Lilo & Stitch*, *Orphan Black*'s sect).
  2. "Both signs in the top tier → mixed, whatever the sum": one marginal +1 (a forensic test, a vaccine) decides the result.
  3. `argue` with stance `against` is always −1, whatever the idea claims (*Rightful Heir*, Stargate's "cloning dooms the race").
  4. Non-genetic therapy has direction 0 (*Lorenzo's Oil* is neutral).
  5. A work aimed at something else (the meat industry in *Okja*, bodily autonomy in *My Sister's Keeper*, *TMNT*'s heroes being mutants) is judged by its genetic product.
  6. Eugenic propaganda gets `science_valence` positive.
- The site's values are unreviewed AI readings, so this is not proof that the coders are wrong. Some site values are themselves doubtful: the eugenic films are "positive" because they endorse eugenics. But in several works (*Splice*, *Rise*, *Twins*, *Home*, *Rightful Heir*), the coders say in their doubts that their own direct reading differs from the derived value.
- **For stage 2 this is the most important point.** The derived portrayal is reliable but not valid in these cases. This is a curator decision (`3_judgements.md` §4).

## 4. T1 against T2 (direct tension analysis)

| measure | pilot | stage 1 |
|---|---|---|
| tensions listed T1 / T2 / both | 94 / 100 / 85 | 97 / 95 / 84 |
| per work | 4.7–5.0 | 4.3–4.4 |
| presence α, leaf | 0.85 | **0.85** |
| presence α, parent | 0.86 (0.84 renumbered) | 0.85 |
| mode identical (α) | 85% (0.70) | 90% (0.68) |
| answer identical (α) | 89% (0.86) | 89% (0.86) |
| centrality identical (α) | 82% (0.65) | 86% (0.70) |

- Agreement is the same as in the pilot, on works that are new to the sheet. The sheet was cleaned of validation examples, so this is a fair test.
- **Weakest tensions** (presence α):
  - 2.1 (0.64): T2 lists it in 7 works, T1 in 4;
  - 2.3 (0.68);
  - 5.6 (0.70);
  - 1.3, 4.1 and 7.2 (0.65), each rare;
  - 5.5 and 7.1: one analyst only.
- **Most frequent** (J1):
  - 2.1.1 in 10 works and 2.4 in 9;
  - then 2.3 (8), 4.2 and 6 (5);
  - then 1.1, 1.4, 2.1, 5.2 and 5.6 (4 each);
  - class 3 never.
- **The disagreements** come from the same family that J1, T1 and T2 all describe. One fact, "made beings used as products or for organs", fires 2.4, 2.1.1, 5.6 and 2.1 together. The analysts differ on how many of those numbers to list (*Orphan Black*, *The Island*, *Splice*, *Okja*, *Never Let Me Go*, *My Sister's Keeper*).

## 5. The adjudicator (J1)

- **J1 lists 94 tensions,** 4.3 per work:
  - it kept all 84 that both analysts listed;
  - it kept 10 of the 24 listed by one analyst only, and dropped 14;
  - it added none.
- **55 adjudications:**
  - by issue: presence 17, centrality 12, answer 11, mode 9, number 6;
  - three works had none (*Where Are My Children?*, *Lilo & Stitch*, *TMNT*).
- **Each analyst against J1:**
  - T1: presence α 0.94, precision 0.94, recall 0.97;
  - T2: α 0.91, precision 0.92, recall 0.93.

  J1 did not side with one analyst.
- **J1's recurring causes,** each with a proposed sheet change (in `J1/feedback.md`):
  1. **One conflict under two numbers.** Examples: 7.1 beside 7.2, 5.5 or 5.6 beside 2.4, 1.5 beside 2.3. The sheet says "one scene can stage two" but gives no test. J1 proposes: a second number only with its own bearer or its own scene.
  2. **Thin evidence kept as secondary:** a warning with no follow-up, a fate line. J1 proposes: a pole is argued for only if a character argues or acts for it in a scene.
  3. **Borders between numbers:**
     - 2.1 against 2.3 when the claim comes from one's own child or spouse ("my child before others" in 2.1 misleads);
     - 2.1.1 against 2.3.1 for harvesting "for the group";
     - two listed cases recorded as new: *The Fly*'s pregnancy is 2.3, and *The Black Stork*'s mercy death is 1.4.
  4. **Centrality** has no criterion. J1 proposes: "the main plot or the resolution turns on it".
  5. **Mode:** a character who moves between the poles; class 4 has no rule for mode.
  6. **Answer:** the analysts read the outcome as the answer, and use `tragic` when one side survives. J1 proposes extending to all classes the class 6 rule (the answer is the side the work endorses), and "tragic only if both are ruined".
  7. **Declining to know with no stated reason** (*Still Alice*): the sheet sends it "by its reason", and none is given.

## 6. The computed rules out of sample

**The revision's gain in precision did not carry over.** The rules are as liberal as the frozen pilot rules were, and their recall holds.

| measure (leaf level) | frozen rules, pilot | revised rules, pilot (in sample) | revised rules, stage 1 (out of sample) |
|---|---|---|---|
| tensions per coding | 8.8 | 7.7 (7.0 on the pilot sheet's tensions) | **8.5** |
| analysts' tensions per work | ~4.9 | ~4.9 | 4.3 (J1) |
| precision against T1∪T2 | 0.42 | 0.46 (0.50 on the pilot sheet's tensions) | **0.40** |
| recall against T1∪T2 | 0.68 | 0.65 | **0.70** (A 0.71, B 0.68) |
| precision against J1 | – | – | **0.36** (A and B) |
| recall against J1 | – | – | **0.72** (A 0.73, B 0.70) |
| computed A against B, presence α | 0.80 | 0.80 | 0.79 |
| central tensions recalled | A 25/32, B 21/32 | A 24/32, B 21/32 | A 27/34, B 24/34 (J1's central) |
| mode identical with the direct reading | 40–49% | – | 38–43% |
| answer identical with the direct reading | 56–63% | – | 45–57% |

**A note on the in-sample figure.** The handoffs give precision 0.52 and recall 0.65 at 7.0 tensions per coding. Rerunning the unchanged rules on the pilot codings reproduces `computed_revised/` exactly: 309 tensions in 40 codings, 7.7 per coding, precision 0.46 and recall 0.65 against T1∪T2. Counting only the tensions the pilot analysts could list (leaving out 2.8, 5.6, 7.1 and 7.3, added in draft 9) gives 7.0 per coding, precision 0.50 and recall 0.65. That is almost certainly the basis of the handoff's figure; I could not reproduce the last 0.02. Either way, out of sample the precision falls back to where it was before the revision (0.40 against T1∪T2).

**Over-firing.**
- There are 240 firings where J1 has no such tension, summed over the six coder folders. In 74 of them an analyst explicitly weighed the tension and rejected it.
- The worst tensions:

  | tension | over-fires |
  |---|---|
  | 2.1 | 23 |
  | 2.5 | 19 |
  | 2.8 | 16 |
  | 1.1 | 16 |
  | 2.2 | 16 |
  | 1.2 | 15 |
  | 2.3.1 | 14 |
  | 6 | 13 |

- Several of these (2.1, 2.2, 2.5, 2.3.1, 1.1, 6) were already over-firing in the pilot. The revision moved the problem rather than removing it. 2.8 is new in draft 9 and over-fires from the start.

**Under-firing.**
- 4.2 is found in 1 of 5 works.
- 1.4 in 1 of 4 (A) and 0 of 4 (B).
- 4.1 is never right: 0 hits and 11 false positives.
- 1.2 in 1 of 3.

**Central tensions missed with both codings:**
- *The Boys from Brazil* 5.1;
- *Lorenzo's Oil* 4.2;
- *The Black Stork* 1.4;
- *Rise* 2.4;
- *Never Let Me Go* 1.2 and 2.1.1;
- *Still Alice* 4.2.

**Best rules:** 2.4 (precision 0.78–0.80, recall 0.78–0.89), 1.2.1, 1.3, 1.5, 5.1 and 7.3. 2.1.1 is moderate (precision 0.55–0.67, recall 0.60–0.80).

**Mode.**
- The revised rules now output `dilemma` 49 and 54 times, and `implicit` 77 and 66 times.
- The analysts say `opposition` 80% of the time, `dilemma` 12% and `implicit` 5%.
- Mode is still the rules' weakest output.

**What this means.** The curator made the direct reading the measurement and the rules a check (`4_analysis.md` §3). These results support that ruling.
- As a check, the rules are useful for **recall**: they find 70–73% of J1's tensions and about 75% of the central ones, from facts coded blind.
- They are not usable for **presence**: about two of three computed tensions are not in J1.
- Their mode and answer should not be used.

## 7. `central_conflict` sentences

- A and B again agree closely in all 22 works: same protagonist, same opponent, same stake. All 44 are in `comparison_tables.md` §7.
- The two sets differ in emphasis only. For *28 Days Later*, A writes about "staying human" and B about the soldiers' plan to enslave the women. For *Still Alice*, A writes about her self and work and B about her dignity and the family's sacrifice.
- **Mapped to J1's tensions:**
  - 2.4, maker and made: *Splice*, *Lilo & Stitch*, *Rise*, *Orphan Black*, *Okja*, *My Sister's Keeper*;
  - 2.1.1, using another: *The Island*, *Never Let Me Go*, *Orphan Black*, *Okja*;
  - 5.1 to 5.3, nature, nurture and the copy: *Boys from Brazil*, *Twins*, *Like Father, Like Son*, *Rightful Heir*;
  - 6, inclusion: *GATTACA*, *TMNT*;
  - 1.2.1 and 4.2, illness: *Still Alice*, *Lorenzo's Oil*;
  - 1.4, mercy death: *The Black Stork*;
  - 1.1 and 1.5, the scientist's hubris: *The Fly*.
- **Parts that fit no listed tension:**
  1. **Faith against proof:** *Rightful Heir*, "whether a manufactured figure can still serve the faith". Both analysts recorded it as new, independently, and J1 kept it.
  2. **Belonging and family made by choice:** *Lilo & Stitch*, "a place to belong" against the social worker. It is filed under 5.4 and 6, but the sentences are about family, not about a group's inclusion.
  3. **Lay parents against medical authority:** *Lorenzo's Oil*. It is filed under 7.2 (urgency against caution). The sentences stress the refusal of the doctors' verdict, which is closer to the pilot's "how science should be done" family.
  4. **Abortion and social pleasure against parenthood:** *Where Are My Children?* It is filed under 2.1 and 2.2. The analysts and the coders both treat the regret as the point.
- All six coders found the sentence easy, and none wanted to change one.

## 8. New tensions

Both analysts, independently:

| New tension | Work | J1 |
|---|---|---|
| Faith against proof or evidence | *Rightful Heir* | kept as new, central |
| Compassion for animals against human safety | *28 Days Later* | kept as new, secondary |
| The right not to know one's genetic fate | *Still Alice* | kept as new, secondary: the sheet sends declining to know "by its reason", and the dossier gives none |

One analyst only, reassigned by J1:
- T2's woman's choice over her pregnancy against the father's claim (*The Fly*) became 2.3.
- T2's mercy death decided for another (*The Black Stork*) became 1.4.

Noted as doubts by T1: reproductive autonomy against the sanctity of unborn life (*Where Are My Children?*, filed under 2.1), and identity through dissolution (*Still Alice*, *The Fly*).

Compared with the pilot:
- **Personhood** did not recur as new. *Splice*, *Rise* and *Lilo & Stitch* went to 2.4, 5.2, 5.4 and 6.
- **Forbidden kinship** (now in 2.3) was used without complaint for *Home*, though T2 says it "strains" there and for *Splice*.

## 9. The anthology rule on *Stargate SG-1*

- **The rule was not tested as intended.** Neither coder applied `anthology`. Both found a continuing genetic arc (the Asgard's cloning and genetic decay), so by `1_foundations.md` (Units) the series is coded "as one arc".
- **The two coders then differed on scope:**
  - A2 coded the arc only: 12 actions, with the standalone genetic episodes left uncoded.
  - B2 coded the arc plus four standalone episodes with an ending (Loki, Anna, Nirrti, the Prior plague): 18 actions.
- **The result:** 14 of 16/23 participants matched, 11 of 12/18 actions aligned, and the same derived values (mixed).
- **The gap in the rule:** it has no case for a series with one continuing genetic arc *and* many standalone genetic episodes. Both coders and both analysts flag it.
- **The dossier** gives one sentence per episode. Both analysts rated the work low in confidence, and the coders marked it `complete` only with a doubt.

## 10. Feedback, summarised and ranked

### Coders (A1–A3, B1–B3)

1. **The portrayal direction rule (§4), raised by all six.** The causes are listed in §3 above. It is the dominant problem, as in the pilot, and it is now visible in the site comparison.
2. **S8 (action target) cannot be met in creation stories.** Raised by five. The never-drop list alone exceeds 15. Long serials lose arcs (*Orphan Black*, 17–19 actions). One coder wants a rule for choosing among never-drop acts.
3. **Withheld care is ruled three ways** (A1, B1, both first). §2.3 says help declined; §2.4 gives "the doctor who withholds treatment" as a `by_omission` example; the killing ruling says always `damage`. (Both coders nevertheless coded the same acts, so it did not lower agreement here; the low `by_omission` α is the `no`/`not_applicable` sentinel.)
4. **Every abortion is a `prevent`, so it is genetic** (A1, B1). This pulls *Where Are My Children?* into the thread with no technique that fits and no direction rule.
5. **"The agent is never the proxy"** gives `no_one` consent to parents deciding for their own children, the same as for strangers (A1, A3).
6. **Products and the genetic thread:**
   - S1(b) leaves most of a product-centred film off the thread (*Lilo & Stitch*);
   - rule (c) does not reach from pathogen acts (*28 Days Later*'s soldiers).
7. **S10 ties the agency of inheritance to knowing the risk, not to choosing to reproduce:** *Home*'s deliberate inbreeding becomes non-volitional.
8. **Shared `order` numbers** make judgement references ambiguous (A1). Actions need a unique id.
9. **Low-yield slots:** the portrayal traits, `method` (never filled), consent on speech acts, and `beneficiary` and `defies` on minor acts.
10. **Missing terms**, each proposed by at least two coders:
    - affiliation `civil_society` or `activist`;
    - technique `fusion`;
    - purpose `eradicate` or `liberate`;
    - motive `jealousy`;
    - act `compete`;
    - relation `maker_of`;
    - a `decided_by` value for faith, memory or bonds;
    - a consent value for a parent as proxy.
11. **Dossiers:**
    - *Okja* and *Like Father, Like Son* contradict themselves between the synopsis and the Fate lines;
    - *The Black Stork* mixes the film with the real case;
    - the series dossiers are thin.

### Analysts and adjudicator (T1, T2, J1)

1. **One fact, many numbers:** made beings used as products fire 2.4, 2.1.1, 5.6 and 2.1 together. All three raise it.
2. **Borders:** 2.1 against 2.3 (family claims), 2.1.1 against 2.3.1 ("for the group"), 5.1 against 5.2, 5.4 against 6, 2.3 against 4.1.
3. **Who counts as a "maker"** for 2.4: the parents of a saviour sibling, a society, an industry (T1, T2).
4. **No criterion for central** (J1). **Answer** read as the outcome, and **tragic** used loosely (J1, T1).
5. **Declining a genetic test with no stated reason** falls through the 2.5 redirect (all three).
6. **Thin series dossiers;** dilemmas are hard to justify because the dossiers rarely show a character torn inside (T1).
7. **No home for reproductive and genetic-testing choices** (T2).

## 11. For your decision before stage 2

These are listed, not applied. The codebook, the sheet, the rulings and the rules are unchanged.

1. **The derived portrayal (§3).** It is reliable (21 of 22) but matches the site in only half the works, and the coders say it misreads several. Options:
   - fix the direction table (damage to a product; `argue` by what the idea claims; a threshold instead of "both signs → mixed"; therapy);
   - add a slot for what the work is aimed at;
   - or let the judgement analyst give the portrayal directly, with the derived value as a check, as was decided for the tensions.
2. **Rules with internal contradictions,** each a small fix:
   - withheld care (`by_omission`);
   - abortion as `prevent`;
   - parents as proxy for consent;
   - unique action ids;
   - the anthology rule for a series with an arc plus standalone episodes;
   - definitions for the `regime` values;
   - `practice_at_end` (α 0.48 on the values);
   - the sentinels `no`/`not_applicable` (`by_omission`) and `not_stated`/`not_applicable` (`technique`).
3. **S8:** raise the target for creation stories and serials, or rank the never-drop acts.
4. **The portrayal traits and `method`:** drop them, or change what the dossiers report. The evidence rule is not what keeps them empty.
5. **Anchoring:** run the cheap test in §2 (a separate judgement analyst on the A codings) before stage 2, or separate the roles in stage 2 directly.
6. **The tension sheet:** J1's seven changes (§5), and the three new tensions (faith against proof, animals against human safety, the right not to know). Neither the sheet nor its examples were changed, so stage 2's analysts would meet the same borders.
7. **The computed rules:** keep them as a recall check only (§6). Do not revise them on these 22 works if you want a later out-of-sample test. If you do revise them, the precision problem lies in 2.1, 2.5, 2.8, 2.2, 1.1 and 1.2.

## 12. Curator decisions (2026-12-11, after this report)

Applied to `3_judgements.md` (draft 7), `2_facts.md` (draft 10) and recorded in `pilot/rulings.md` ("After stage 1"):
- the makers' perspective stated as a rule of the judgement analysis (eugenic propaganda has `science_valence` positive, as intended);
- acts on a product by who does them (maker +1, others ending a threat −1, others from prejudice 0);
- `argue` by what the idea proposes; identity and hereditarian ideas 0;
- `mixed` only when the smaller side carries a third of the weight;
- `overall_portrayal` follows `science_valence`; `heredity_stance` (nature or nurture) reported apart;
- a test used only to identify a person or kin: direction 0 (for *Home*; my reading of "revise the rules affected");
- the slot fixes of §11.2: withheld care, `prevent`, the sentinels, `instigator`, `regime`, `practice_at_end`.

Not changed: the tension sheet, the computed rules (which still count every `prevent` as genetic), the rubric (`agents/evaluate_titles.md`), and the portrayal traits (pending).
- (later, same day) portrayal traits may be coded from a dossier label on how the work presents the character, marked `trait_basis: label` (`2_facts.md`, `1_foundations.md`, `pilot/format.md`);
- the tension rulings: J1's seven proposals (point 5 modified: a character who changes sides shows the answer, not a dilemma; point 7: the right not to know is a case of 2.5 and the act shows the answer), faith against proof as a case of 7.1, compassion for animals as a case of 2.3.1 (protecting one at the cost of exposing others), the maker of 2.4, and the pole order of forbidden kinship (`6_tensions.md` draft 10, `pilot/tension_sheet.md`, `pilot/tension_format.md`).
