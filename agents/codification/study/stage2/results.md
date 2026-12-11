# Study stage 2: results (run 2026-12-11)

Stage 2 is the restart after the stopped first launch (`../stage2_stopped/`). The frozen documents
were `2_facts.md` draft 12, `3_judgements.md` draft 9 (directions judged by the analyst; required
`analyst_reading`; series in units) and `6_tensions.md` draft 12 with its sheet and format. Nothing
in them was changed during the run, and the computed rules ran frozen at the pilot version.

**The run** (`plan.md`, `launch.md`):
- **119 works:**
  - 77 new: 10 of them reliability works, 10 already coded in stage 1b;
  - 20 pilot works, re-coded as a development set;
  - 22 validation works.
- **32 agents:**
  - coders A1–A12, one per work;
  - B1 and B2, who coded the 10 reliability works again;
  - tension analysts T1-bN and T2-bN, in six batches;
  - adjudicators J-b1 to J-b6.

Files:
- `comparison_tables.md` and `.json`: all the figures, made by `../compare.py`;
- `computed/`: the frozen rules' output;
- `vs_stage1b/`: the stage 1b works re-coded;
- `run_problems.md`: every problem the agents reported, as relayed during the run;
- `run_scripts/`: the output and blindness checks.

Figures are given as **stage 1b → stage 2**.

**Caveat:** coder reliability rests on 10 works, as in stage 1b, so its α values are unstable for rare values. The tension figures rest on all 119 works.

## 0. Validation and conduct

- **Files.**
  - All 129 codings, 357 tension files (T1, T2, J) and 32 `feedback.md` are present and parse, with no nulls.
  - Every judgement has a `direction` and a `direction_reason`, and every coding has an `analyst_reading`. A2 had left 15 reasons empty for direction 0 and filled them on request, changing nothing else.
  - Two values are outside the documents: a `kind` change written as `"human, animal"` instead of a list (A4, B2).
  - There are 13 approximate minimum-set gaps over 129 codings (stage 1b: 2 over 20).
- **Usage limit.** Six agents (A1–A5, T2-b2) were stopped by the account's usage limit and resumed from their own files. Nothing was lost.
- **Helper defaults.** A2 and A5 built helpers that filled default sentinels. On resuming they were told to check each default against the dossier and list it in `doubts`, and they did.
- **Blindness** (all 1,196 tool calls checked by `run_scripts/blindness.py`):
  - no agent opened `data/titles/`, `source_data/`, another agent's folder, an earlier stage or a forbidden document;
  - each adjudicator read only its own analysts' folders.
- **One hygiene lapse.**
  - Five analysts (T1-b1, T2-b2, T1-b4, T2-b4, T1-b6) dumped dossiers into shared files at the scratchpad root (`b2.txt` to `b6.txt`) instead of their own folders.
  - The timestamps show that each write was read back by the same agent within two seconds, with no other agent's write in between.
  - Each analyst therefore read only its own dossier dumps; nothing passed between agents.
  - Fix for the next run: the prompt should say that temporary files also go in the agent's own folder.
- **Format points.**
  - The adjudicators repeated a tension number four times, which is now allowed. `compare.py` keys tensions by number, so it counts each repeat once (301 entries are counted as 296).
  - A9 added an `agent` key to judgements because action orders are shared (§2, item 8).
- **`compare.py` extended** (stage 1b's figures are unchanged; the order of tied items may differ):
  - folder groups (T1 = all the T1-bN folders), and `--plan` for the works expected of each folder;
  - optional tension inputs;
  - `direction` agreement, `analyst_reading` against the derived value, and unit matching for series;
  - the computed B codings are scored only on the works B coded. Without this they scored a recall of 0.06 over 119 works.

## 1. Coder reliability (A against B, 10 new works)

### Derived values and judgements: hold

| measure | stage 1b | stage 2 |
|---|---|---|
| `overall_portrayal` A = B | 10 of 10 | **9 of 10** |
| `science_valence` A = B | 10 of 10 | 9 of 10 |
| element judgements, α (n) | 0.76 (123) | **0.76 (127)** |
| participants / actions | 0.82 / 0.74 | 0.82 / 0.72 |
| **direction**, α (identical) | – | **0.75 (85%)** |
| direction, participants / actions | – | 0.92 (96%) / 0.66 (78%) |
| `fate_earned` | 0.86 | 0.87 |
| `scientist_ethics` | 0.71 | 0.88 |

- **The one portrayal split is *Big Mouth* "Twenty Two and You"** (A5 neutral, B2 mixed). B2 explains it: "hiding a genetic result = −1" turns a vain father's condemned act into a point for genetics, and that makes three jokes `mixed`.
- **Directions, now judged by the analyst, agree as well as the judgements do.**
  - All 19 direction disagreements are ±1 against 0. None has the opposite sign.
  - The question is whether an element points toward genetics at all, not which way it points.
- **The same derived values hold on the stage 1b works** (`vs_stage1b/`): stage 2's A codings agree with stage 1b's A codings at α 0.72 and with its B codings at 0.74, and give the same `overall_portrayal` in 8 of 10. The two that changed follow the curator's rulings after stage 1b:
  - *Married in Name Only* is now positive, the site's value, through the forgoing-children ruling;
  - *Men in Black* is now neutral, through the plot-device ruling.
- **Series in units.** *One Piece* was split by A9 and B1 into the same two arcs. Both units derive negative for both coders.

### Facts: lower than stage 1b

| slot | stage 1b | stage 2 |
|---|---|---|
| `act` | 0.93 | 0.82 |
| `agents` | 0.76 | 0.60 |
| `patients` | 0.52 | 0.40 |
| `purpose` / `motive` / `beneficiary` | 0.61 / 0.57 / 0.58 | 0.45 / 0.38 / 0.40 |
| `success` / `trait` / `defies` | 0.63 / 0.65 / 0.63 | 0.43 / 0.48 / 0.51 |
| `patient.consent` | 0.81 | 0.56 |
| `affiliation` / `narrative_role` | 0.80 / 0.79 | 0.88 / 0.75 |
| `known_at_start` | 0.57 | 0.66 |
| `practice_at_end` (values) | 0.87 | 0.42 |
| `regime` | 1.00 | 0.20, see below |
| relations, mean F1 per work | 0.50 | 0.47 |

- **Segmentation diverges in the long or many-stranded works.**
  - B coded 148 actions against A's 126, and judged 199 elements against 166.
  - *One Piece* has 29 actions from A and 39 from B, with 19 aligned.
  - *Big Mouth* has 11 actions from A and 16 from B, with 6 aligned.
  - Every action slot is compared only on the aligned actions, so poor alignment lowers them all.
- **`regime` and `access` are mostly a format split.**
  - B1 and B2 wrote the per-society list even when only one society is shown.
  - Read by value, the two agree in 8 of 10 works.
  - The real disagreement is whether *Life in Bloom* and *War of the Worlds* contrast two societies.
- **The portrayal traits are still almost never filled:** 1.0% / 1.4% of characters (stage 1b 0.9% / 1.25%).

## 2. The derived portrayal against the coder's reading and the site

### `analyst_reading` (new): the coder's own reading differs in 23 of 129 codings

They also differ in 3 of 21 series units. Every case is listed in `comparison_tables.md` §3. They fall into four groups.

1. **Genetics as a device or a joke; derived gives a value, the coder reads neutral (10 works).** *Rightful Heir*, *The Escape* (2016), *NightMan*, *Creator*, "In the Flesh", "Family Gay", *Hobbs & Shaw*, *Bedtime for Bonzo*, *Island Claws*, *Bigfoot vs Krampus*. One minor element, often in a lower tier, sets the value.
2. **Sympathy, redemption or a good scientist lost; derived is more negative than the reading (10).** *Lilo & Stitch*, *Married in Name Only*, *Boston Legal*, *Starbuck*, *My Sister's Keeper*, *Stargate Atlantis*, *TMNT: Mutant Mayhem*, *One Piece* (Egghead, both coders), *Children of Auron*, *Extraordinary Measures*.
   - The creature's redemption, a maker who is neither sponsor nor actor, and non-genetic therapy all get direction 0 or enter no tier.
3. **Sign errors from the worked readings (2).** *28 Days Later*: condemned activists who free a lab animal count for genetics. *Dual*: a villain who evades a genetic regime counts the same way.
4. ***Life in Bloom* (Michurin), both coders independently.** It derives positive because it praises planned control of heredity, but the film attacks Mendelian genetics by name. The direction question does not say whether "genetics" means genetic intervention or genetic science.

### Against the site (`data/titles/`, excluding `pending` and `not_evaluated`)

| measure | stage 1 | stage 1b | stage 2 |
|---|---|---|---|
| derived = site | 10 / 11 of 20 | 7 / 7 of 8 | **56 of 74 (76%)** |
| the validation works | 10 / 11 of 20 | – | **14 of 20** |
| the coders' own reading = site | – | – | 58 of 74 |

By origin:

| origin | derived = site |
|---|---|
| new | 20 of 28 |
| stage 1b | 8 of 8 |
| development (pilot) | 14 of 18 |
| validation | 14 of 20 |

| site \ derived | positive | neutral | mixed | negative |
|---|---|---|---|---|
| positive (8) | 7 | 1 | 0 | 0 |
| neutral (3) | 0 | 3 | 0 | 0 |
| mixed (9) | 1 | 0 | **0** | **8** |
| negative (54) | 1 | 4 | 3 | 46 |

- **The site's `mixed` is never reproduced.** Eight of its nine mixed works derive negative: *Lilo & Stitch*, *Third Twin*, *Rightful Heir*, *My Sister's Keeper*, *Orphan Black*, *Warning Sign*, *One Piece* and *Multiplicity*. This is group 2 above seen from the site: the derivation keeps the harm and drops the good side.
- **Four works the site calls negative derive neutral:** *Star Trek II*, *Unloved*, *Annihilation* and *Happiness*. In all four the coder reads neutral too: the genetics is a label or a cause the story leaves open.
- **The coders' own readings match the site only slightly better** (58 against 56). The gap between the derivation and the site is not mainly in the rule. The coders also read the site's mixed works as negative.

## 3. Tensions

### T1 against T2

| measure | stage 1b | stage 2 |
|---|---|---|
| tensions listed T1 / T2 / both | 23 / 23 / 20 | 302 / 307 / 269 |
| per work | 2.3 | 2.5 |
| presence α, leaf | 0.86 | **0.87** |
| mode identical (α) | 90% (0.71) | 93% (0.74) |
| answer identical (α) | 90% (0.87) | 90% (0.87) |
| centrality identical (α) | 80% (0.61) | 86% (0.68) |

- **The weakest tensions by presence α are 2.2 (0.58) and 2.6, 2.8, 2.9 and 4.1 (0.66).** All are rare. Of the frequent ones, 6 (0.73) is the weakest, and 2.1.1 (0.92), 4.2 (0.91) and 2.4 (0.87) are the strongest.
- **Works with no tension:** *What Lies Beneath*, *Inspector Gadget*, *Chicago Med* and *Troll 2* (J). In all four the genetics is a job label, a diagnosis or a coda.

### The adjudicators

| measure | stage 1b | stage 2 |
|---|---|---|
| adjudications, per work | 13 (1.3) | 144 (1.2) |
| by issue | presence 6, centrality 4, other 3 | presence 50, centrality 37, answer 24, mode 19, number 14 |
| analyst against J, presence α | 0.93 / 0.93 | 0.95 / 0.92 |
| analyst against J, precision / recall | 0.91 / 0.95 | 0.94 / 0.96 · 0.91 / 0.95 |

- **J kept** all 269 tensions both analysts listed, and kept 27 of the 71 listed by one analyst only. It added none (`missed` 0).
- **By batch:** 20, 18, 30, 26, 29 and 21 adjudications.
- **The six adjudicators' recurring causes** (their `feedback.md`):
  1. **A second number for a conflict already recorded.** All six raised it. A new bearer, a single line or "a scene of its own" is taken as a new good. The sheet itself double-lists cases (forced sterilisation under 1.4 and 2.3.1; reversion under "5.2 and 1.5").
  2. **Centrality has no test.** Five adjudicators raised it, and it is the second-largest issue (37). "Turns on it" does not separate what launches the plot, what the climax is set in and what is backdrop.
  3. **The implicit mode.** The "defied" clause lets an implicit 1.1 attach to any made being. A victim who only suffers is counted as carrying a pole. A harm that no one weighs passes the presence rule, which inflates genre works.
  4. **Answers.**
     - `open` is used both for "the work leaves it unsettled" and for "the dossier has no ending";
     - `compromise` is given when the winner pays a cost;
     - `tragic` is given when both bearers die although the work endorses one side;
     - in class 5, the work's sympathy and the story world's outcome disagree (*Code 46*).
  5. **The dossier's own framing lines** ("Message", critics, once a director's statement) are used as poles or answers.

### New tensions

- **The one new tension kept: *Life in Bloom* (Michurin), "fixed heredity against directed heredity".** Both analysts found it independently (T1 framed it as "orthodoxy against dissent"), and J-b3 kept it as new and central. It is the tension version of the coders' Michurin problem in §2.
- **Candidates the analysts folded into listed numbers:**
  - **Enhancement against humanity, and positive eugenics** (*One Piece*, *Yor*, *The Very Idea*): put under 1.4 or 1.3 by T1-b3, T1-b6 and T2-b6.
  - **Deterrence**, building a weapon for security (*Hawaii Five-O*, both b4 analysts, under 1.1).
  - **Distributive justice** (*The Good Fight*, both b4 analysts, under 6).
  - **Are the infected still persons?** (*Happiness*, both b5 analysts, under 2.3.1; 5.6 covers only made beings).
  - **Love against heredity** (*Dobie Gillis*), **animal welfare against use** (*Boston Legal*), **engineered superiority beaten by experience** (*Star Trek II*).

## 4. The computed rules (frozen)

| measure | stage 1b | stage 2 |
|---|---|---|
| tensions per coding | 6.6 | 6.1 (A) |
| reference tensions per work | 2.2 | 2.5 |
| precision against J | 0.23–0.25 | 0.27 (A) / 0.24 (B) |
| recall against J | 0.73 | **0.65 (A)** / 0.73 (B) |
| J's central tensions recalled | 8/11, 9/11 | 128/191 (67%), 12/16 |
| mode identical with J | 25–38% | 50% (A) |
| computed A against B, presence α | 0.75 | 0.72 |

- **Recall falls to 0.65 over the full set.** The weakest tensions are 1.3 (0 of 5), 1.4 (1 of 11) and 2.9 (0 of 3): eugenic societies and preventive killing, which the facts do not encode.
- **Over-firing:** 586 tensions with no counterpart in J. An analyst had weighed and rejected 228 of them. They are led by 2.1 (63), 1.1 (52), 2.1.1 (41) and 2.2 (41).
- The rules remain a recall check and nothing more, as decided.

## 5. The agents' feedback, ranked

Ranked by how many agents raised each problem independently and how much it moves the results. The full list, with each agent's cases, is in `run_problems.md`.

### Coding (14 coders)

1. **Worked readings give the wrong sign** (A1, A2, A6, A7, A12, B2, and A8 in part).
   - "Resisting an engineered nature", "reversing an alteration", "others ending a threat", "hiding a genetic result" and "a maker destroying its product" are each −1 by rule. Condemned or endorsed, they then count the wrong way.
   - Cases: *28 Days Later*, *Dual*, "Family Gay", *Creator*, *Ultraviolet*, *Big Mouth*, *Stargate Atlantis*. Also the documents' own Dalek example: the Doctor's scruple counts as support for creating the Daleks.
   - Two coders of *The Witch: Part 2* (A1 and B2) found that one act fits both "a maker controlling" (+1) and "a maker destroying" (−1). They propose a single test: does the act keep the programme going or end it?
2. **A weak element decides the portrayal** (A3, A4, A5, A7, A9, B1; A1 on the threshold).
   - When the top tier is empty or cancels out, one lower-tier element sets the value: *Starbuck*, *Hobbs & Shaw*, *Rightful Heir*, *Married in Name Only*.
   - Two incidental acts make `mixed`, and the "a third" threshold fires at one against two.
   - Proposed: a minimum weight before a tier decides, else `neutral`.
3. **Sympathy for what genetics made, and the good scientist, never reach the portrayal** (A1, A8, A9, A12, B1). *Lilo & Stitch*, *TMNT*, Egghead, *Children of Auron*. Sympathetic practitioners who are neither makers nor sponsors get a direction but enter no tier.
4. **Genre, register and intensity never enter the derivation** (A1, A7, A10, A11, B2). A slapstick one-line serum weighs the same as a bioweapon thriller, and a MacGuffin virus counts like a theme.
5. **Non-genetic therapy and lab-made drugs** (A2, A3, A8, A11; A4 on `by_heredity`).
   - A lab-made vaccine or antidote is a `create`, hence genetic, but non-genetic therapy gets direction 0. The two rules disagree.
   - Works that celebrate medical research come out neutral: *Lorenzo's Oil*, *Extraordinary Measures*, *Contagion*, "Miri".
6. **What "genetics" means for the direction** (A9, B1, independently on *Life in Bloom*): genetic intervention, or genetic science?
7. **Units and length.**
   - The units rule has no case for several arcs without stand-alone episodes (A1, A7, A9, B1: *One Piece*, *Stargate SG-1* in 11 units).
   - It is unclear whether a participant in two units is judged once or per unit.
   - The S8 length targets are exceeded in most action films and series, often by the protected endings alone (A2, A3, A5, A7, A8, A12, B2).
8. **Actions have no unique id**, so a judgement's `ref` is ambiguous when orders are shared (A5, A9).
9. **The act decision key collides.** "Kept from existing → `prevent`" against "a killing is always `damage`": A10 and B2 both found it on *War of the Worlds*. Also `modify` against `damage` for a genetic killing (B1).
10. **`by_heredity` is too wide or undefined:** treatments of inherited disease, genetic tests, whippings, a thiamine drug, accidental alteration (A4, A7, A2, B1, B2).
11. **The thread rules drop central plots** (A2, A11, A12, A6).
    - Caesar's captivity and Quaritch's hunt are dropped.
    - *What Lies Beneath* has 0 actions.
    - *Happiness* is pulled in although "nothing genetic is described".
    - "Plans never carried out" clashes with "coded even when stopped" (*Yor*, *Orbiter 9*).
    - `halt` is never genetic (A10).
12. **Missing sentinels and terms.**
    - `foresight: not_stated` (A3, A7, A12), `knows_origin: not_stated` (B1).
    - Consent cases: a parent deciding for a child, consent given by an earlier self, an embryo transferred in secret.
    - Proposed terms: `ancestor_of` (A1, A10), purpose `remediate` (A4, B1), `contested` for `genetic_status` (A4, A9), purpose `eliminate`, and others.

### Tension sheet (12 analysts, 6 adjudicators)

1. **One conflict, one number.**
   - Every adjudicator, and the overlaps the analysts name:
     - 2.4 / 5.6 / 7.3 / 2.1.1 for a creature treated as an experiment (five analysts);
     - the GATTACA premise read as five numbers (T1-b2, T2-b2);
     - 1.1 / 1.3 / 1.4 for eugenic or designed-race plots (T1-b6, T2-b6).
   - Also two rules that conflict: bred outsiders go to 2.1.1 under 2.3.1, but to 2.4 by the 2.4 precedence rule (T2-b6).
2. **Centrality** (five adjudicators; the second-largest issue).
3. **The implicit mode and the "defied" clause:** an implicit 1.1 for every made being; harm with no argued good (T1-b1, T1-b2, T2-b5, T2-b6, J-b2, J-b3, J-b5).
4. **2.4 is too wide:**
   - breeding companies and accidental transformations count as makers;
   - there is no rule for third parties who own, enforce or protect the creature (T2-b1, T1-b3, T2-b3, T2-b4, T1-b4, T2-b5, T1-b6).
5. **The answer values** (§3, cause 4).
6. **A sole bearer who changes sides has no mode** (T1-b1, T2-b1, T1-b4).
7. **Does 4.2 cover one person's hereditary disease?** (T1-b2, T1-b3, T2-b3, T1-b5).
8. **The sheet's own examples contradict its rules:**
   - *Multiplicity* is listed under 2.1, although career against family is 2.3;
   - *Pokémon* is listed under 2.7, but the dossier shows revenge given up, not forgiveness;
   - forced sterilisation is listed under two numbers.
9. **Dossiers.**
   - The TV and wiki-only dossiers lack endings, motives and arguments: *Orphan Black* compresses five seasons into a summary, and several dossiers have no ending at all.
   - The *Orphan Black* dossier tags no labels with sources, so its traits stay `not_stated` (A6).
   - B2 proposes a `coding_basis` value for a fan-wiki summary.

## 6. For the curator's decision

1. **The direction worked readings** (§5 coding 1). Should each fixed −1 reading become a question about what the act does to the programme (keeps it going or ends it)? The analyst already judges direction.
2. **A minimum weight** before a tier decides, else `neutral`. This would settle group 1 of §2 and the "a third" threshold.
3. **The good side of genetics.** Should sympathy for a made being, a maker's redemption and a sympathetic practitioner who is neither sponsor nor actor enter the derivation? This is the site's `mixed` gap: 0 of 9 reproduced.
4. **Non-genetic therapy and drugs:** direction 0, or counted as the practice the work praises? It decides *Lorenzo's Oil*, *Extraordinary Measures* and *Contagion*.
5. **Genetics, the science, against genetic intervention** (*Life in Bloom*). Also whether to add the new tension, fixed against directed heredity.
6. **Register:** should comedy and plot-device genetics enter the derivation, for example through `prominence` or `register`?
7. **The 23 works where the reading differs from the derived value** (§2) are for the curator to read.
8. **Units and ids.**
   - A rule for series with several arcs, and whether a participant is judged once or per unit.
   - Unique action ids.
   - Whether the S8 length targets should exclude the protected acts.
9. **The tension sheet.**
   - One number per conflict, with a precedence list for the 2.4 / 5.6 / 7.3 / 2.1.1 cluster and for 1.1 / 1.3 / 1.4.
   - A test for centrality.
   - Restrict the implicit mode and the "defied" clause.
   - Split `open` from "no ending given".
   - Correct the *Multiplicity* and *Pokémon* examples.
   - Decide whether 4.2 covers a hereditary disease and whether to add enhancement.
10. **The next run:** tell agents that temporary files also go in their own folder; allow `foresight: not_stated`.
