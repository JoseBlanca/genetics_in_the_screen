# Coding genetics stories, 4: analysis (early draft, 2026-11-26)

What is computed from the coding. A separate question from how to code (curator): different
analyses can select different data. This draft is carried over from the previous single document
and will be revised once documents 2 and 3 are settled. Section references to the old document
(§1.x, §4, §5) point to `codification_draft3.md`; the current slots are in `2_facts.md` and
`3_judgements.md` (`framing` and `stance` are now the `judgement` of the value judgement analysis; `fate` is now the outcome
of the action that ends a participant's story).

## 1. Computed, not coded

### 1.1 Genetic roles

Computed **for each action, from that action and the earlier ones only**, so the sequence never
leaks later events. When a participant has several, the first in this order is used in
signatures: `maker` > `sponsor` > `product` > `tester` > `source` > `carrier` > `investigator` >
`authority` > `kin` > `public` > `other`.

| Role | From |
|---|---|
| `maker` | intentional agent of `create`, `prevent` or `modify` |
| `sponsor` | instigator of a maker's action |
| `product` | product of `create` or `transmit`, or patient of `modify` |
| `tester` | agent of a genetic `discover` |
| `source` | patient with role `source` |
| `carrier` | agent of `transmit`, or `genetic_status` disease_variant or trait_variant |
| `investigator` | agent of a non-genetic `discover` or of `reveal`, not a maker |
| `authority` | agent of `rule`, or of `confine` or `halt` with collectivity organisation |
| `kin` | related (§3.3) to a maker, product, source or carrier |
| `public` | population patient, not a product or carrier |
| `other` | none of the above |

### 1.2 Descriptors

| Descriptor | Computed as |
|---|---|
| victims | patients with a harm outcome, by genetic role, kind and relation (the curator's facet 4: created being = product; test subject; practitioner = maker; close ones via relations; social group, descendants, public via collectivity) |
| punished | the same for patients judged `condemned` (value judgement analysis) |
| victim and victimiser | a product that is later the agent of a harm |
| creator punished | a maker later harmed by its product, or that dies after its product's harm |
| defies design | a product made with purpose weapon, labour, spare_parts or control that later acts with purpose protect, or accepts or frees others |
| helpless | a maker whose product is later confined or used by another agent, or who suffers an `unforeseen` harm from it |
| consent deficit | share of capable or incapable patients of intentional genetic acts whose consent is not `agreed` or `proxy`; animals reported apart |
| vulnerable patients | patients unborn, children, captive or `incapable` |
| means only | `use` or `confine`, or `create` with purpose in resources or weapon, where the patient is not a beneficiary and consent is missing |
| conflicted proxy | proxy consent by a guardian who is also agent or beneficiary |
| warning ignored | `argue` with purpose `protect` addressed to an agent who then performs a genetic act, followed by a harm from it |
| dual use | the same product (being or thing) acting or used with two different purposes |
| why things go wrong | **nature**: first harm from a `nonvolitional` or agent-`none` cause with no intentional act behind it; **accident**: first harm `unforeseen`; **hubris**: harm `foreseen`, or after an `achieved` genetic act with motive curiosity or ambition; **malice**: motive cruelty, or purpose weapon against unconsenting patients; **power**: an organisation agent or instigator with purpose labour, spare_parts, weapon or control; **nothing**: no harm on the thread. Validated by hand on about 40 works |
| point of view | the genetic role of the protagonist (the participant the dossier follows) |
| scale | the largest collectivity among harmed patients |

---

## 2. From the coding to the objectives

### 2.1 Moral valence

| Measure | Computed as |
|---|---|
| **shape** | over intentional genetic actions and everything that follows from them through `caused_by`: benefits minus harms, weighted by domain (life highest) and by collectivity of the patient (population highest); plus the consent deficit and the share of harms `intended` or `foreseen`. Summarised as positive, negative, mixed or neutral with thresholds set on the pilot |
| **misfortune** | harms from nonvolitional or agentless causes (inherited disease, a natural plague), reported apart: they are not a moral shape |
| **verdict** | `portrayal` (§4), with the stances |

What the site can show: the portrayal per decade, continued; the gap between shape and verdict
(works that endorse harmful interventions, condemn beneficial ones); why works are negative (the
"why things go wrong" descriptor, victims, consent deficit) per decade and technique; the valence
per technique and per purpose.

### 2.2 Clustering

Only facts go in (§1, §3, §5); the judgement and intent layers and the themes describe the
clusters. `thin` and `anthology` works are left out.

1. **Feature vector per work.** Two sets:
   - a **core set of about 30 indicators**, chosen after the pilot by frequency and
     informativeness (act branches present, technique branches, purpose branches, consent
     missing, `unforeseen`/`foreseen` harm, victim and victimiser, creator punished, product
     confined or used, practice_at_end, regime, arena), for latent class analysis;
   - the **full set** (leaf-level acts, `branch[agent role → patient role]` pairs, all
     descriptors and facets; several hundred binary features, rare ones dropped), for
     Jaccard-based hierarchical clustering.
2. **Ordered sequence** of `act[agent role → patient role]` per work, compared by local alignment
   (Smith–Waterman, normalised by length so episodes and serials are comparable; substitution 0
   for the same leaf, 0.5 for the same branch, 1 otherwise, lower when the roles match). Run after
   the feature clusters have been reviewed.

The clusterings are compared (adjusted Rand index); where they agree, the story type is robust.

### 2.3 Typical plots

For each sequence cluster: the **consensus sequence** (steps present in at least half the members
after multiple alignment) is the typical plot; the **medoid** is its most typical real work. The
plot is written in words from the consensus with the most frequent slot values at each step, and
illustrated by the medoid and two or three members. Recurrent sub-sequences across clusters (the
warning ignored, the late discovery of one's origin, the creation turning on its maker) are
reported as **beats**, with their frequency per decade.

### 2.4 Agent types

The unit is the participant. Features: traits (§3), genetic roles, acts performed and suffered,
purposes, motives, instigator present or not, success, outcomes caused and received, consents
obtained and given, and the value judgements and `fate_earned` values. Clustered separately for:
- **scientists and clinicians who are makers or testers**: the kinds of scientist. Haynes's and
  the new types are then tested as patterns: alchemist = ambition or curiosity + indifferent +
  work_only; idealist = compassion + heal + scrupulous; helpless (§6.2); company or military
  scientist = an organisation instigator of that affiliation + orders; saving a loved one = love;
  detective = tester or investigator, not a maker; unfeeling = `warmth: cold`; stupid virtuoso =
  `eccentric` + `unworldly`; repentant = `attitude_to_own_work: regretful`. The share of
  scientists each pattern covers, and the clusters none covers, are results. (To rewrite, from the
  scientist-types review, 2026-12-10: the population is every scientist and clinician plus every
  intentional agent or instigator of a genetic act; types are built as cells of three computed
  axes, function (maker, sponsor, tester, warner, explainer, opponent, subject) × setting
  (independent, institutional, captive, real person) × disposition (motive, consent, foresight,
  ethics, attitude to own work, portrayal traits, with `not_stated` as its own level), plus each
  figure's arc and fate; clustering is the check. Participants with fewer than 2 actions are
  reported by rule, not clustered.)
- **products**: the kinds of creation;
- **sponsors and authorities**: the kinds of institution;
- **carriers and kin**: the figures of heredity dramas.

---


## 3. Elemental tensions and prototypes (curator, 2026-12-10)

Elemental tensions (`6_tensions.md`) and prototypes (`5_prototypes.md`) are results of the analysis, never coded
labels. They are the third layer of the coding, the one of highest inference (`1_foundations.md`
principle 7), and are found by two tracks that are compared.

**Which track measures** (curator, 2026-12-11, after the pilot, `runs/archive/codification/pilot/results.md`): the direct
analysis (§3.2) is the measurement of the tensions a work stages, their mode and their answer. The
two tension analysts agreed at α 0.85 on presence; the computed rules, though reliable across coders
(α 0.80), had a precision of about 0.4 against the analysts and no simple filter improved it. The
computed track (§3.1) is a check: it ties each tension the analysts find to coded facts, so a result
can be traced, and it flags tensions the analysts may have missed, which are then looked at again.

### 3.1 Computed from the coding
Each tension is a set of explicit rules over the facts and judgements: indicators of each pole, the
mode (dilemma, opposition, implicit) and the answer (a pole, compromise, open, tragic) from the
pole-tagged judgements. The rules are written down, so anyone can inspect them, and they can fail:
a work where the rules find no tension is a result, not an error. Prototypes are matched as
combinations of tensions and plot patterns.

The pole tags and the mode are computed here, never coded (`6_tensions.md`). The rules read motives by
leaf, never by the branches of the motive tree: `curiosity` sits under "self" and `belief` under "a
cause" for coding's sake, and a rule reading branches would score pure research as selfishness and
an ideologue as devoted to others.

Alongside, the **discovery** track: a works × features matrix decomposed (non-negative matrix
factorisation or latent classes), its components named by the curator (`6_tensions.md`, "How tensions can
be found"). Components that match no listed tension are candidates for new ones.

### 3.2 Found directly (the measurement)
A separate pass by **tension analysts**, part of the analysis pipeline, not coders: they work from
the dossier with the tension list, never from the fact coding, and record, for each tension staged, the tension (or a new one in free text), its mode, the bearer of
each pole and the work's answer. This is interpretation, done in the open and kept apart from the
facts. The list is a starting point, not a limit: tensions it does not name are recorded as new.

Two analysts read each work independently. Where they disagree on a tension's presence, mode or
answer, a third pass (an adjudicator who reads both analyses and the dossier, but not the codings)
decides, and records why. The adjudicated result is the work's tensions; the agreement between the
two analysts is reported per tension, as the reliability of the measurement.

### 3.3 Comparing
- **Computed against direct:** agreement per tension (precision and recall of the rules against the
  tension analysts, and between the two analysts). Where they disagree, either a rule is wrong or
  the analysis is; both are inspected.
- **Against `central_conflict`** (`3_judgements.md` §3.5): the sentences written before any list
  are grouped and mapped to tensions. Sentences that fit no tension are candidates for new tensions (human
  against nature and one against many came up this way, from the curator).
- **No gold set** (curator, 2026-12-10): labels from the curator would bias the result toward what
  the curator already thinks; the analysts must be free to find what nobody listed. The curator
  judges the results.

### 3.4 Checks against bias
The coding is judged by four tests (curator, 2026-12-10):
1. **Inference level.** Facts should be answerable by watching; agreement between coders measures
   how much interpretation enters each slot.
2. **It can say no.** No slot presupposes a tension or an answer; a tension is never coded directly in
   the facts or the judgements.
3. **It can express the opposite.** For each tension, the coding can record its absence and its other
   answer (science plainly good; a maker who simply cares), and stories no tension foresees.
4. **It supports several readings.** The same facts allow different moral readings (a sacrifice
   read as a Kantian violation or a utilitarian good); the coding does not choose between them.

**Blindness.** The fact coders and judgement analysts never read `5_prototypes.md`, `6_tensions.md` or the
notes and reviews about them; the tension analysts do not code facts and never see the codings.
