# Study stage 1b: results (run 2026-12-11)

Stage 1b is the new gate after the curator's revisions to stage 1 (`../stage1/results.md` §12): `2_facts.md` draft 10, `3_judgements.md` draft 7, and `6_tensions.md` draft 10 with its sheet and format.

It ran on the **10 new works marked `double_coded`** in `works.json`. No coding document names them, and nobody had looked at them.

| work | type, year |
|---|---|
| *Married in Name Only* | film, 1917 |
| *The Wild, Wild Planet* | film, 1966 |
| *Star Trek*, "Miri" | episode, 1966 |
| *Flesh for Frankenstein* | film, 1973 |
| *Doctor Who*, "Genesis of the Daleks" | episode, 1975 |
| *My Daughter Hildegart* | film, 1977 |
| *Carnosaur 2* | film, 1995 |
| *NightMan*, "Constant Craving" | episode, 1998 |
| *Men in Black: The Series*, "The Take No Prisoners Syndrome" | episode, 1998 |
| *Avatar: The Way of Water* | film, 2022 |

Two dossiers are thin: *NightMan* (3.2 kB) and *Men in Black* (2.2 kB).

The agents were the same as in stage 1:
- coders A1 and B1 (first five works) and A2 and B2 (last five);
- tension analysts T1 and T2;
- the adjudicator J1, after both analysts.

The prompts were unchanged. Nothing in the documents was changed during the run. The computed rules ran frozen.

Files:
- `comparison_tables.md` and `.json`: made by `../compare.py`;
- `computed/`: the frozen rules' output.

Figures are given as **stage 1 → stage 1b**.

**Caveat:** 10 works is a small sample. α is unstable for rare values: a slot can be 90% identical and still have a low α. Read the "% identical" column beside it.

## 0. Validation and conduct

- **Files.** All 70 files are present and parse, with no nulls and no terms outside the documents. There are two approximate minimum-set gaps (both *Carnosaur 2*). All seven agents wrote their own `feedback.md`.
- **Blindness** (tool-call paths):
  - the coders read only `rulings.md`, `format.md`, the three coding documents and their dossiers;
  - the analysts read only the sheet and the format;
  - J1 read only those, T1, T2 and the dossiers;
  - no agent opened `data/titles/`, another agent's folder or stage 1.
- **One format gap.** T2 recorded 2.3.1 twice for *Carnosaur 2*: a rescue and a self-sacrifice, with opposite answers. The format does not say whether a number can repeat. J1 dropped the self-sacrifice, which nobody contests. `compare.py` keys tensions by number and counts only one of them.
- **`compare.py` fixes made during this analysis** (none changes any stage 1 or pilot figure):
  - the per-work action counts were overwritten by a helper's name;
  - a one-item list now counts as equal to the plain value. Stage 1b's coders wrote `narrative_role` and other slots sometimes as `["x"]`, sometimes as `"x"`.

## 1. Did the fixes work?

### The derived portrayal: yes

| measure | stage 1 | stage 1b |
|---|---|---|
| `overall_portrayal` A = B | 21 of 22 | **10 of 10** |
| `science_valence` A = B | 21 of 22 | 10 of 10 |
| matches the site, A / B | 10 / 11 of 20 | **7 / 7 of 8** |

- *NightMan* and *Men in Black* are `pending` on the site.
- **The one miss is *Married in Name Only*.** The site says positive; both coders say neutral.
  - The 1917 film presents a couple's chaste marriage, to avoid passing on a feared hereditary insanity, as their duty.
  - Under the makers' perspective that is eugenics endorsed, so positive.
  - But abstaining from children is coded as no genetic act, so it has no direction, and the result is neutral (B1, A1).
- **The rule changes did what they were meant to:**
  - the eugenic films are no longer negative through `heredity_stance`;
  - "mixed" no longer arises from one minor act;
  - *Hildegart* is `anti_determinist` for both coders, and its portrayal follows `science_valence` (negative).

### The weak slots

| slot | stage 1 | stage 1b | note |
|---|---|---|---|
| `regime` | 0.46 | **1.00** (10 of 10) | fixed by the definitions |
| `practice_at_end` (values) | 0.48 | **0.87** (9 of 10) | fixed |
| `by_omission` | 0.52 (sentinel) | **1.00** | fixed |
| `instigator` | 0.60 | 0.58, 92% identical | rare values; most actions `none` for both |
| `affiliation` | 0.87 | 0.80, 86% | holds |
| `patients` | 0.64 | **0.52**, 53% | still the weakest action slot |
| `technique` (sentinels merged) | 0.75 | 0.53, 87% | a new gap (§2) |
| `by_heredity` | 0.70 | 0.29, 88% | rare; one new gap (§2) |
| `purpose` / `motive` / `beneficiary` | 0.74 / 0.70 / 0.70 | 0.61 / 0.57 / 0.58 | lower, on thinner dossiers |
| `narrative_role` | 0.70 | 0.79 | |
| `patient.consent` | 0.69 | 0.81 | |
| relations, mean F1 per work | 0.71 | **0.50** | worse; thin dossiers give few relations |

### Judgements

| measure | stage 1 | stage 1b |
|---|---|---|
| element judgements, α (n) | 0.86 (385) | 0.76 (123) |
| participants | 0.83 | 0.82 |
| actions | 0.88 | 0.74 |
| `fate_earned` | 0.92 | 0.86 |
| reversals (endorsed against condemned) | 4 | 1 |

Most disagreements are `unmarked` against `condemned` (14 of 19).

**Is the fall from 0.86 to 0.76 real?** The works were resampled with replacement, 5000 times. The
two 95% intervals overlap (stage 1: 0.81–0.92; stage 1b: 0.65–0.88), but the interval of the
difference excludes zero (0.04–0.16). A permutation of works between the stages gives a one-sided
p of 0.04. So the fall is probably real, but small and uncertain. It is concentrated in two works,
*Flesh for Frankenstein* and *Carnosaur 2* (69% identical each); the other eight are at 81–100%.
Its cause cannot be separated: the works are new to the coders, the dossiers are thinner, and the
rules changed.

### The portrayal traits with dossier labels: barely used

- The traits are filled for **0.9% / 1.25%** of characters (stage 1: 0.7% / 1.2%).
- Nine traits carry a `trait_basis`, five of them `label`.
- These dossiers give few labels. B1 also points to a conflict between two rules: the dossier labels these works do give are stereotypes ("mad scientist"), and `2_facts.md` says stereotypes are not coded.

## 2. New problems the coders found

All four coders found the same first problem.

1. **Incidental or non-genetic "genetics" weighs in full.**
   - *Flesh for Frankenstein*: the dossier says "No Genetic Intervention". The creatures are corpses assembled and reanimated. Yet the assembly is a `create`, and so genetic, and its condemned acts decide the portrayal (A1, B1).
   - "Miri": the dossier doesn't say whether the life-extension experiment was genetic (B1).
   - *Men in Black* (a plot-device clone), *NightMan* (a vampire cured "by DNA strand manipulation") and *Carnosaur 2* (A2, B2): two minor judgements decide the result.
   - Here the derived value still agrees with the site where the site has one. The coders, though, doubt that these works say anything about genetics.
   - The rubric already has a rule of this kind: mutations by radiation count only when the story frames them genetically.
2. **"Damaging a product to end its threat" misfires in war stories** (A2). In *Avatar*, Jake defeating the recombinant Quaritch counts −1, as resistance to genetics. But Quaritch is an enemy soldier; his threat does not come from his making.
3. **`technique` for genetic acts with no genetic method** (A1, A2, B2). Examples:
   - explosives on the Dalek incubators;
   - assembling corpses;
   - a couple abstaining from sex;
   - acts that are genetic only through `by_heredity`, such as a son held hostage.

   Neither `not_stated` nor `not_applicable` is true.
4. **Taking genetic material** (draining a man for his DNA) is not a genetic act, so the harm to the donor has no proper place (A2, B2).
5. **`by_heredity` fires on kinship used as leverage** (a threat to a villain's son) and then forces consent coding (B2).
6. **Eugenics without technology has no direction** (B1, A2). Examples: the abstention of *Married in Name Only*, and a eugenic upbringing in *Hildegart*.
7. **The thread rule hides villains' off-thread acts**, so they never reach the minimum set (A2, B2: *Avatar*'s whale slaughter).
8. **A moral hesitation leaves no trace in the facts** (A1). The rule "a refusal later reversed is not coded" erases the Doctor's "Have I the right?", which is the moral centre of "Genesis of the Daleks".
9. **Smaller points:**
   - a killing during sex is both `damage` and `use`;
   - which judgement goes in the minimum set when a judgement changes (A1, A2);
   - dossiers whose sources contradict each other (*Carnosaur 2*'s two origins);
   - `after` defined one way and used another in the example;
   - missing terms: motive `jealousy` (again), `freedom`; purpose `reward`; techniques `abstention`, `assembly`.

## 3. Tensions

### T1 against T2

| measure | stage 1 | stage 1b |
|---|---|---|
| tensions listed T1 / T2 / both | 97 / 95 / 84 | 23 / 23 / 20 |
| per work | 4.4 | **2.3** |
| presence α, leaf | 0.85 | **0.86** |
| mode identical (α) | 90% (0.68) | 90% (0.71) |
| answer identical (α) | 89% (0.86) | 90% (0.87) |
| centrality identical (α) | 86% (0.70) | 80% (0.61) |

- Agreement holds at the stage 1 level.
- **Fewer tensions per work.** These works stage fewer conflicts on their genetic thread. *Men in Black* has only 5.3, *Hildegart* only 2.4, and *Avatar*'s genetic thread has only 6 and 5.4. The new rules ("argued in a scene", "one conflict, one number") also remove the thin and duplicate listings, as intended.

### The adjudicator

- **13 adjudications in 10 works**, 1.3 per work (stage 1: 55 in 22, 2.5 per work).
  - By issue: presence 6, centrality 4, number 1, mode 1, answer 1.
  - Three works had none. J1 added nothing.
- **J1 lists 22 tensions:** it kept all 20 that both analysts listed, kept 2 of the 6 listed by one analyst, and dropped 4.
- **Each analyst against J1:** presence α 0.93, precision 0.91, recall 0.95 (both).
- **The rule changes work:** mode and answer splits fell from 9 and 11 to 1 and 1.
- **J1's recurring causes** (`J1/feedback.md`):
  1. The 4.2 note ("made and released by humans, often 1.1 as well") together with 1.1's "the act of creating a being itself" invites 1.1 for any made threat. Two of the three 1.1 disagreements are this.
  2. The "own bearer or own scene" test for a second number does not separate cases, because every beat has a bearer.
  3. The sheet doesn't say whether centrality is judged within the genetic thread or the whole work.
  4. 1.4 does not clearly cover forgoing children to avoid passing on a hereditary disease.
  5. When a twist dissolves the conflict and both goods survive, the analysts split between `compromise` and `open`.
- **The analysts' other points:**
  - no tie-breaker for 7.2 against 2.3.1 (a doctor who tests an untested cure on himself to save the group, "Miri");
  - the whistleblower is listed under both 2.2 and 2.8;
  - does 5.1 cover acquired natures (vampirism)?
  - which of 6, 5.4 and 1.5 when a group excludes the genetically different;
  - a maker and a creature who are both villains (Davros and the Daleks);
  - can **unborn or future people carry a pole?** "Visibly at stake" requires someone named and shown, so a eugenic film's central duty to the unborn can never count (T1).

### New tensions

- **Preventing a future evil by destroying it now, against the right to destroy** ("Genesis of the Daleks": "Have I the right?"). Both analysts found it independently, as central, and J1 kept it as new. It is close to 2.3.1 (sacrificing another for the many) but has no group of one's own, and its victims are not yet guilty.
- **A eugenic duty to unborn children against the wish for children and a full marriage** (*Married in Name Only*). T1 recorded it as new; J1 put it under 1.4, which the sheet partly supports. This is the same question as J1's point 4 and T1's "unborn people".

## 4. The computed rules (frozen)

| measure | stage 1 | stage 1b |
|---|---|---|
| tensions per coding | 8.5 | 6.6 |
| reference tensions per work (J1) | 4.3 | 2.2 |
| precision against J1 | 0.36 | **0.23–0.25** |
| recall against J1 | 0.72 | **0.73** |
| J1's central tensions recalled | 75% | A 8/11, B 9/11 |
| mode identical with J1 | 42% | 25–38% |
| computed A against B, presence α | 0.79 | 0.75 |

- The analysts now list half as many tensions, and the rules have not changed, so precision falls.
- Recall holds at 0.73. The rules remain a usable recall check and nothing more, as decided.

## 5. Verdict on the gate

- **The fixes held on unseen works:**
  - the derived portrayal agrees between coders (10 of 10) and with the site (7 of 8);
  - the defined slots (`regime`, `practice_at_end`, `by_omission`) agree;
  - tension analysis is as reliable as before, with half the adjudications.
- **What remains is mostly new and smaller.** The most important item is **how genetic an act must be to enter the portrayal** (§2.1). All four coders raised it. It decides works at the edge of the corpus (assembled corpses, plot-device clones), and it is a scope question for the curator.

## 6. For the curator's decision before stage 2

1. **Genetic framing.** Should an act enter the genetic thread and the portrayal only when the dossier frames it genetically? This mirrors the rubric's rule for radiation mutations. *Flesh for Frankenstein* would then have little or no genetics. Alternatives:
   - weight the portrayal by `prominence`;
   - leave the rule as it is.
2. **A made being's threat.** "Damaging a product by others to end its threat: −1" would apply only when the threat comes from its making (its engineered nature). A made being who is simply a combatant gets 0 (*Avatar*).
3. **Eugenics without technology.** Code a couple abstaining from children, or a planned eugenic upbringing, as genetic acts: `prevent` or `raise` with `by_heredity: yes` and techniques `abstention` / `upbringing`. They then get direction +1, and *Married in Name Only* would come out positive under the makers' perspective.
4. **`technique` for genetic acts with no genetic method.** Allow `not_applicable` for acts genetic only through `by_heredity` or through revealing a fact. Add `assembly` and `abstention`.
5. **Taking genetic material** (blood or DNA for a genetic act) as a genetic `use`.
6. **Labels against stereotypes.** Can a stereotype label ("mad scientist") fill the trait it implies (`mental_state: unstable`)? The trait paragraph currently forbids coding stereotypes.
7. **A moral hesitation** ("Have I the right?") recorded as a fact, for example an `argue` by the agent against its own act, coded even when the act then goes ahead.
8. **The tension sheet:**
   - **(a) Unborn and future people:** can they carry a pole? This matters for eugenic works.
   - **(b) 1.4:** extend it to forgoing children because of heredity.
   - **(c) The new tension of preventive destruction:** add it, or make it a case of 2.3.1.
   - **(d) 1.1 for made threats:** only when someone argues humility or the danger of making, not for every made threat.
   - **(e) Centrality:** judge it within the genetic thread.
   - **(f) A twist that dissolves the conflict with both goods intact:** `compromise`.
   - **(g) A number may repeat** for two distinct conflicts in one work.
   - **(h) The smaller tie-breakers:** 7.2 against 2.3.1; the whistleblower (2.8); 5.1 and acquired natures; 6 against 5.4 against 1.5.

## 7. The curator's decisions (2026-12-11)

Applied in `2_facts.md` draft 11, `3_judgements.md` draft 8, `6_tensions.md` draft 11 and
`pilot/tension_sheet.md`; summarised in `pilot/rulings.md`, "After stage 1b".

1. Genetic framing: an act enters the portrayal when it helps to show how genetics and its
   practitioners are portrayed, genetic or not; a genetic element that is only a plot device gets
   direction 0.
2. A made being's threat: −1 only when the threat comes from its making. *Avatar*'s recombinants
   were made by the company to hunt Jake, so they stay −1.
3. Eugenics without technology: forgoing children because of heredity is a genetic `prevent`; a
   eugenic upbringing is a genetic `raise`; both +1.
4. `technique: none` for genetic acts with no genetic method.
5. Taking DNA is a genetic `use`; blood only when taken for its genes.
6. A sourced stereotype label fills the traits it states; untagged labels are not used.
7. A moral hesitation is an `argue` by the agent against its own act.
8. (a) Unborn and future people can carry a pole. (c) New tension 2.9, preventing a future evil
   against the right to destroy.

   (b) Forgoing children because of heredity is a case of 1.4. (d) A made threat stages 1.1 only
   when someone in the story carries or opposes the making. (e) Centrality is judged within the
   genetic thread. (f) A twist that dissolves the conflict with both goods intact: `open`. (g) A
   number may repeat for two distinct conflicts.

   (h) The smaller tie-breakers and the analysts' other points (2.4 with evil creatures, sides
   carried only by the dead or by records, an uncontested self-sacrifice) are left to the
   adjudicator case by case, to be revisited after stage 2.
