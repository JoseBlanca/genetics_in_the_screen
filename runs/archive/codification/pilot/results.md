# Pilot results (run 2026-12-10)

Six agents ran in parallel on the 20 works of `format.md`: coders A1, A2, B1, B2 (facts, then judgements) and tension analysts T1, T2. The tension rules (`tension_rules.md`, `compute_tensions.py`) were used unchanged from commit c215afe.

The full tables are in `comparison_tables.md` and `comparison_tables.json`, made by `compare.py`, which you can rerun. This file interprets them. Nothing in the codebook, the rules or the sheet has been changed.

## 0. Validation and conduct

- **Files.** All 120 JSON files are present and parse, and none contains a `null`. All six `feedback.md` were written by the agents themselves.
- **Vocabulary.** Every value of a vocabulary slot is a term defined in `2_facts.md` or `3_judgements.md`. Proposed new terms went to `proposals`, as asked.
- **Minimum set.** Every protagonist and antagonist is judged, and so is every action with a harm-to-life outcome or with a protagonist or antagonist harming another. This check is approximate: "ends a participant's story" is read as a life-harm outcome.
- **Blindness.** I checked every tool call in the six transcripts. No agent opened another agent's folder, `data/titles/`, `source_data/`, `round2/`, `prototype_test/`, the tensions or prototypes documents, or the rules. The coders never opened the tension sheet, and the analysts never opened the coding documents.
- **Not verifiable.** Each coder reports that its `central_conflict` came first and was never changed. The files were later rewritten with the judgements, so the order cannot be checked from the files.
- **Caveats for every number below.**
  - All six agents are the same model reading the same dossiers. Their agreement measures the codebook's clarity for one reader type, and it probably overstates what two human coders would reach.
  - Participants are matched by name tokens, and actions are aligned on the sequence of acts. Units left unmatched are excluded from α, not counted as disagreements.
  - Nominal α is unstable for skewed slots. For example, `stance` is 94% identical but has α 0.13, because nearly every value is `not_applicable`.

## 1. Coder A against coder B

### Units

| unit | A | B | matched |
|---|---|---|---|
| concrete participants | 219 | 214 | 187 (86%) |
| ideas, knowledge, practices | 51 | 40 | 28 (~60%) |
| actions | 236 | 224 | 200 aligned, 178 with the same act |
| relations (same a, relation, b) | 178 | 191 | 131 (mean F1 per work 0.67) |
| judged elements | 342 | 315 | 275 |

Segmentation is the main source of disagreement. The coders mostly agree on who is in the story, but about a quarter of the actions and a third of the relations and ideas exist for only one coder.

### Slots, ranked (α, on matched units)

- **Good (α ≥ 0.8):**
  - context: `prominence`, `time`, `realism`, `register`, `audience`, `social_axis`, `coding_basis` (all 1.00);
  - actions: `backstory` 0.94, `act` 0.88, `revealed_late`, `technique`, `expression`, `by_heredity`;
  - ideas: `claim` 0.95, `borne_out` 0.94;
  - patients: `role` 0.97;
  - participants: most traits (`kind`, `sex`, `origin`, `collectivity`, `genetic_status`: 0.87–0.93), `narrative_role` 0.82, `expertise` 0.80.

  The portrayal traits (`manner`, `warmth`, …) also score about 0.9, but only because both coders wrote `not_stated` about 90% of the time. The agreement is on absence.
- **Fair (0.65–0.8):**
  - action `agents` 0.79, `agency` 0.79, `by_omission` 0.78, `heritable` 0.77;
  - patient `consent` 0.76, outcomes (domain and valence) 0.75;
  - context `based_on_real_events` 0.78, `access` 0.74, `regime` 0.71;
  - action `success`, `trait`, `purpose`, `motive`, `beneficiary`: 0.65–0.66.
- **Poor (< 0.65):**
  - `defies` 0.63: `none` against `not_stated` when the dossier is silent;
  - `instigator` 0.61;
  - `known_at_start` 0.59;
  - `practice_at_end` 0.59;
  - `affiliation` 0.56: lay people with no institution were coded `unknown`, `independent`, `family` or `not_applicable`, which accounts for 55 of the 73 disagreements;
  - `patients` 0.52: who counts as a patient;
  - `hybrid` 0.62, with few cases.

  For `motive` and `purpose`, most disagreements are one coder giving a value and the other `not_stated`, not a conflict between two values.

### Judgements

- **Element judgements:**
  - all elements judged by both: α 0.72 (80% identical, n = 275);
  - participants: α 0.82;
  - actions: α 0.67.

  Most disagreements are between adjacent values (endorsed or contested against unmarked). There are only 7 outright reversals (endorsed against condemned).
- **Other judgement slots:**
  - `fate_earned` α 0.72;
  - `scientist_ethics` α 0.82, but on only 27 pairs, most of them `unmarked`.
- **Derived values:**
  - `overall_portrayal` 18 of 20 identical (α 0.79);
  - `heredity_stance` 18 of 20 (α 0.83);
  - `science_valence` 17 of 20 (α 0.70).

  The splits are *Starbuck* (positive against negative), *Annihilation* (neutral against negative), *Species* (science mixed against negative) and *Womb* (hereditarian against anti_determinist).
- **Reliable is not the same as right.** Both coders of each pair independently question several derived values:
  - the anti-eugenic works (*Tomorrow's Children*, *The Masterpiece Society*) come out "negative", the same as cloning horror;
  - the comedy *Multiplicity* comes out "negative";
  - "animal or alien nature will out" counts as hereditarian (*Moreau*, *Eve*, *Species*), and so do horror premises (*Godsend*, *Womb*);
  - *Starbuck* comes out negative for one coder, from a single condemned act.

  You should look at these.
- **Against the site's existing values** (`data/titles/*.json`, `evaluation.overall_portrayal`; read by the main session only, after the run). 18 of the 20 works have a value. The derived portrayal matches it in 17 of 18 for coder B and 16 of 18 for coder A.
  - The only miss for both coders is *Multiplicity*: the site says mixed, both coders say negative.
  - A's *Annihilation* (neutral) is the other miss for A.
  - The site's values are themselves mostly AI-made and unreviewed. The site also counts the anti-eugenic works as negative. So the coders' objections are largely to the rubric's definition of portrayal, not to the rule that derives it.

## 2. T1 against T2 (direct tension analysis)

- **Counts.** T1 lists 94 tensions (4.7 per work) and T2 lists 100 (5.0). Both list 85 of them.
- **Presence.** α 0.85 at leaf level and 0.86 at parent level, over all work × tension cells.
- **Mode.** 85% identical (α 0.70). The disagreements are implicit against opposition.
- **Answer.** 89% identical (α 0.86).
- **Centrality.** 82% identical (α 0.65).
- **Weakest tensions.**
  - 2.2.1 (α 0.46): "lay" persistence, while the persisters are usually experts.
  - 2.2 (0.63): it overlaps 2.4 when a maker rules its creature.
  - 5.1, 5.4, 5.5 (~0.6): rare.
  - 1.1 (0.70): T2 adds it in three works.

  Every disagreement comes from these overlaps, which both analysts also named in their feedback (§6).
- **Most frequent tensions** (both analysts): 1.1, 2.1.1, 2.4, 2.1, 6, 4.2, 5.2, then 1.2, 5.3, 2.3.1. Only 2 of the 20 works stage class 3.

## 3. Computed against direct

The computed rules are **reliable but too liberal**.

- **Computed A against computed B:** presence α 0.80. Given the two codings, the rules give much the same result.
- **Volume:** about 9 tensions per coding, against about 5 for the analysts, as the smoke test predicted.
- **Accuracy, leaf level, against each analyst:** precision 0.37–0.38, recall 0.63–0.72. At parent level: precision about 0.43, recall about 0.73.
- **Central tensions:** recall is better for the tensions both analysts call central (25 of 32 for A, 21 of 32 for B).
- **Central tensions the rules miss with both codings:**
  - *Blade Runner* 1.2 (the demand for more life);
  - *Masterpiece Society* 1.3 and 1.4;
  - *Moreau* 2.4;
  - *Species* and *Annihilation* 4.2;
  - *Eve* 5.2.
- **Over-firing** (computed in works where neither analyst lists the tension, summed over the four coder folders):

  | tension | over-fires |
  |---|---|
  | 2.2 | 20 |
  | 2.3 | 19 |
  | 5.4 | 18 |
  | 2.1 | 17 |
  | 2.5 | 14 |
  | 2.3.1 | 13 |
  | 5.1 | 13 |
  | 1.1 | 12 |
  | 6 | 12 |
  | 2.7 | 11 |
  | 5.5 | 10 |

  Of the 203 such firings, 63 are tensions an analyst explicitly weighed and rejected in `considered_absent`. The others the analysts did not mention.
- **Under-firing:** 4.1 never fires (0 of 2 in both analysts). 5.1 fires in the wrong works: 0 hits and 9 false positives for A, 0 and 7 for B.
- **Best rules:** 1.5 (perfect), 2.4 (precision 0.75, recall 0.86), 4.2 (precision 0.75–1.0, recall 0.5), 5.3 (recall 1.0).
- **Global filters do not fix the over-firing** (tested 2026-12-11 in the scratchpad; the rules are unchanged). Precision and recall against T1∪T2:
  - no filter: 0.42 and 0.68;
  - a pole element must be judged: 0.43 and 0.61;
  - a bearer must be a protagonist or antagonist: 0.47 and 0.58;
  - at least two elements: 0.49 and 0.57;
  - the last two together: 0.51 and 0.51.

  The false positives come from single clauses that fire on ordinary plot elements:
  - 2.2 fires on any `defies: ban`;
  - 2.7 on any revenge;
  - 2.5 on any reveal plus conceal;
  - 5.1 on any tested idea;
  - 5.4 on any child with different genetic and rearing parents;
  - 5.5 on any product made for a role that escapes it.
- **Mode is systematically off.** The rules give `implicit` for 226 of 351 tensions. The analysts mostly say `opposition` (58% and 61%), and they say `implicit` only about 24% of the time. On shared tensions the computed mode matches an analyst 40–49% of the time.
- **Answer matches 56–63%.** The rules output `undetermined` 38 times, which is not a value on the sheet, and `compromise` where the analysts see a pole.

## 4. `central_conflict` sentences

The A and B sentences agree closely in all 20 works: same protagonist, same opponent, same stake. They are the most stable output of the pilot. (All 40 are in `comparison_tables.md` §7.)

- **Mapped to listed tensions.** The sentences map onto these:
  - 2.4, maker and creature: *Alraune*, *Moreau*, *Blade Runner*, *Pokémon*, *Species*;
  - 5.2 or 5.3, nature, nurture and the copy: *Alraune*, *Eve*, *Godsend*, *Third Twin*, *Womb*, *Multiplicity*, *Annihilation*;
  - 1.2, refusing death: *Blade Runner*, *Godsend*, *Womb*, *Helix*;
  - 2.3.1, 2.2 or 3, the regime against the person: *Tomorrow's Children*, *Code 46*, *Masterpiece Society*;
  - 2.1 or 2.1.1, corporate gain: *Third Twin*, *Extraordinary Measures*, *Helix*;
  - 4.2, the epidemic or the predator: *Contagion*, *Species*, *Helix*;
  - 2.5 and 2.3, the right to know and paternal obligation: *Starbuck*;
  - 4.1 and 5.5: *Junior*.
- **Parts that fit no listed tension:**
  1. **Personhood of the made being:** *Blade Runner* ("doubts that they are less human than he is") and *Pokémon* ("beings are not to be judged by their origin").
  2. **The race for priority:** *Life Story* (rival scientists; sexism).
  3. **Forbidden kinship and love:** *Code 46* (the clone of his mother) and *Womb* (the boundary between mother and lover).
  4. **Fear and lies against public health:** *Contagion*.
  5. **Guilt and self-destruction:** *Annihilation*, A's sentence.

  Points 1 to 3 are the same gaps the tension analysts recorded as new (§5).
- **Was the sentence easy?** All four coders found it easy. None wanted to change one.
  - A1 would now stress Roy's mercy in *Blade Runner*, and the ancestry twist in *Tomorrow's Children*.
  - B2 notes that the sentences carry what the slots lose: Starbuck's growing up, and Contagion's "fear and lies". B2 calls them the best check on the derived portrayal.

## 5. New tensions proposed by the analysts

Both analysts, independently:

| New tension | Works | Notes |
|---|---|---|
| Patient rigour against bold intuition (how science should be done) | *Life Story* | central for both |
| The incest taboo (genetic kinship) against love | *Code 46*; *Womb* close | central for both; T2 calls it "sanctity of kinship" |
| Non-interference against rescue | *Masterpiece Society* | secondary for both |
| Loyalty to a partner against the urgency of results | *Extraordinary Measures* | secondary for both |
| Personhood: born human against a person by experience and empathy | *Blade Runner* (T1 records it as new); *Pokémon*, *Species*, *Womb* | T2 names it as missing but files it under 1.1's clause and 6 |

One analyst only:
- the experimental protocol against attachment to the subject (T2, *Junior*; also in *Pokémon*);
- self-destruction against self-preservation (T1, *Annihilation*).

Both analysts also suggest a family of "how science should be done" tensions: intuition against rigour, urgency against caution (2.2.1 widened), and detachment against care.

## 6. Feedback, summarised and ranked

Ranked by how many agents raised each point and by its effect on the results above.

### Coders (A1, A2, B1, B2)

1. **The portrayal derivation (`3_judgements.md` §4) misfires.** All four raise it, and it is the most consequential problem.
   - The direction table has no entry for:
     - agentless or alien genetic change (*Annihilation*, *Contagion*);
     - non-genetic therapy for a genetic disease;
     - kinship acts (*Starbuck*);
     - acts by products;
     - eugenic `prevent`;
     - `argue`, the warning that carries a work's view.
   - Tier 1 is "genetic actions", but most of its −1 acts (`halt`, damage to a product, evasion) are not genetic by §2.4 (B2).
   - "Both signs, so mixed" lets one minor act flip a work, and there is no threshold.
   - Anti-eugenic works score the same as cloning horror.
   - `hereditarian` catches monster logic and horror premises.
   - `anti_determinist` has no effect on the overall portrayal, and identity claims never reach the heredity stance, so the theses of *Pokémon*, *Womb* and *Starbuck* are lost.
   - Genre and register carry no weight.
   - An idea can join a borne-out claim with a condemned policy (*Tomorrow's Children*), and the codebook cannot judge the two parts apart.
2. **S8 (action cap) against S9 (ends never dropped).** Three coders raise it. Nothing orders the actions within groups (a), (b) and (d). The 8-action cap for episodes is too tight. Key turns get dropped: Roy saving Deckard, Montgomery's objection, Bates's falsified data. A1 coded 9 actions for *Eve*, breaking the cap.
3. **The evidence rule loses dialogue and character traits.** Three coders raise it. Lines that only the "How the work presents them" sections report cannot be quoted by fact coders. Examples are Picard's anti-eugenic lines and the scientists calling Alraune an abomination. This empties `argue` and the portrayal traits: the five traits hold a value other than `not_stated` or `not_applicable` in 26 of 1730 cases (1.5%) over all characters with a person's mind (the agents estimated 4–10%, counting eligible scientists).
4. **S1 (genetic thread) leaves out judged characters.** Two coders raise it. Outbreak films lose their pathogen acts and antagonists (*Contagion*'s fraudster), and *Junior* loses its antagonist under S11. The minimum set then cannot see them.
5. **Contradictions in the act rules.**
   - Firing is `damage` by the decision key, but the text's example says `reject`.
   - Mercy killing is `damage` by the list and `care` by intention.
   - Sex is coded as `accept` with consent, but `accept` is not in the consent list.
   - Overuse of a donor is `use`, while the children are the product of a `create`.
   - A self-test is both `use` and `discover`.
   - IVF and insemination count as `create`, which makes reproduction plots genetic (*Junior*).
6. **Slots that need a rule.**
   - `expression`, when the agent and the story predict opposite things (*Alraune*, *Eve*).
   - `success` for experiments: the product made, or the hypothesis.
   - `by_heredity`: too wide (being a product, sex) and too narrow (an agent driven by its own engineered nature).
   - `fate_earned`: it mixes "follows from one's acts" with "deserved" (*Code 46*).
   - One purpose and motive slot for several agents.
   - `defies` `none` against `not_stated`.
   - `foresight` and `valence` have no listed `not_stated`.
   - `known_at_start` has no value for a secret kept from a third party.
   - `regime` values have no definitions.
   - Backstory in frame stories.
   - Which version to code when the dossier mixes versions.
7. **Missing terms**, each proposed by at least two coders:
   - purpose `bond`;
   - relation `rival_of`;
   - `contested` for `kind` and `origin` (Deckard, Maria);
   - role `carrier` (gestational);
   - technique `recombination`;
   - purpose `prove`;
   - act `deceive` or `seduce`;
   - a trait for knowledge about heredity itself (*Life Story* has no genetic action without it).
8. **Low-yield slots** (judged nearly always empty or useless): `heritable`, `version`, `gender`, `life_outside_work` and the five portrayal traits.

### Tension analysts (T1, T2)

1. **1.1 holds two questions.** One is humility against power (should this be made?). The other is whether the making defines the being (personhood). They can get opposite answers. Both analysts want personhood as its own tension.
2. **2.4 overlaps 2.2 and 2.1.1.** 2.4 also has two pairs of poles, so `answer_pole` is ambiguous. The analysts read "first" as the side of the creature, but only by their own choice.
3. **Implicit mode makes presence too easy.** Any villain lets "the viewer" carry the other pole, which inflates 1.1, 2.1 and 2.1.1. Both suggest requiring a named harmed party.
4. **2.2.1 is defined as "lay" persistence**, but the persisters in the corpus are mostly experts.
5. **2.5 assumes the secret protects the one who would learn.** Cover-ups for the keeper's sake do not fit.
6. **Some tensions are hard to tell apart:** 5.1 from 5.2; 3 from 2.3.1 and 1.3; 2.6 from 5.5.
7. **Answers are defined only for some classes.** None is defined for 4.1. For class 5 it is unclear whether "borne out" means what the story world shows or what the work sympathises with. Class 6 has no answer for exclusion the work condemns without showing inclusion.
8. **The dossiers.** Several are thin: *Life Story*, *Helix*, *The Third Twin*, *Annihilation*. They give actions, not deliberation, so dilemmas are probably under-recorded. Some "How the work presents them" fields carry no source tag. Endings often come only from a critic's "Message" line.

## 7. Issues for your decision

These are listed, not proposed. The rules, the rubric and the codebook are unchanged.

- **The computed tensions.** The rules over-fire about two to one. Their modes lean to `implicit`, against the analysts' `opposition`. They output `undetermined`. They miss 4.1 and 5.1 entirely. Revising them was planned for after this comparison. The sheet questions in §6 (1.1 split, 2.4 poles, implicit presence, 2.2.1) bear on the rules as much as on the analysts.
- **The direction rule (§4 of `3_judgements.md`).** The derived portrayal is consistent between coders, 18 of 20 identical. But both coders of each work question it for anti-eugenic works, comedies and horror premises.
- **The open structural rules.** S8 against S9, S1 and the pathogen rules, and the evidence rule against dialogue. These decide what can be coded at all.
- **Candidate new tensions:** personhood, forbidden kinship, and how science should be done.
- **The open curator item.** The `defies: norm` value has not been tested here. No coder asked for it, though B1 asked for an act for social structures with no agent (sexism). The coders' doubts show a different gap in `defies`: an objection by a third party, who is neither the patient refusing nor someone warning of danger (Judith and Ralph in *Godsend*, coded `none` by both A2 and B2).
- **Anchoring.** Each coder judged its own facts. Judgement agreement (α 0.72) and fact agreement are similar, so this run gives no sign of anchoring, but it cannot rule it out.
