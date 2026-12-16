# Design note: three layers, facts → conflicts → judgements

Draft 1 (2026-12-15). A proposal for the curator, not yet adopted. Nothing in `1_foundations.md`,
`3_judgements.md`, `4_analysis.md` or `6_tensions_and_violations.md` changes until it is approved.

## 1. The proposal

The coding runs in three layers, each reading the one before:

1. **Facts** (`2_facts.md`): participants, relations, actions, context. What happens.
2. **Conflicts** (`docs/theory/6_tensions_and_violations.md`): the violations (MV, NV),
   moral tensions (MT), ways of knowing (WK) and accounts (AC) the work stages, read from the facts
   and the dossier. How the work frames its conflicts.
3. **Judgements** (`3_judgements.md`, reduced): the work's judgement on each element, the fates, and
   the derived values (the portrayal, and the stances), read from the conflicts and, for what lies
   outside them, from the facts.

Before all three, as now, the coder writes `central_conflict` blind (step 0).

## 2. Why

- **A reader grasps the conflict first and judges the parts by it.** Hammond is `contested` because
  of the tension he embodies; the cloning is `condemned` because it is the violation in that story.
  Judged one by one, without the conflict, the elements lost their context: the closed rules for
  the direction toward genetics covered each case that prompted them and failed on the next
  variation (stopped stage 2 run), and the derived portrayal matched the site in only 10 and 11 of
  20 works on stage 1.
- **The direct reading of conflicts is the reliable one.** In the pilot the tension analysts, reading
  the dossier, agreed at α 0.85 on presence; the rules computing tensions from facts and judgements
  had a precision of about 0.4 against them (`runs/archive/codification/pilot/results.md`). The layer that measures well
  should feed the layer that measured poorly, not the other way round.
- **The overlaps resolve.** Each thing is coded once, in one layer, and summaries are derived:

| Today | In the layered design |
|---|---|
| the creators' view written twice (judgements §1 rule 5 and §2; tensions §1.4), as "makers" in one and "creators" in the other | written once in `1_foundations.md`, one term |
| `heredity_stance` (judgements §4), read from endorsed ideas, two values | derived from AC-H1 (`borne_out`: nature → hereditarian; nurture, will or luck → anti-determinist; `together`, `open` → unmarked) |
| `identity_stance` (judgements §4) | derived from AC-G1 and AC-G2 (a person borne out → person defines; a thing, or identity following the body → origin defines) |
| `scientist_ethics` (judgements §3.3) | derived from the scientist's entries: a moral tension borne by the scientist in dilemma mode → conflicted; a violation by the scientist → indifferent; neither → scrupulous or unmarked (or the slot is dropped) |
| `fate_just` and MT-E3 | MT-E3's answer and the violations' `outcome` are evidence for `fate_just`, which is still judged |
| `contested` and the answer `open` | kept as they are, each in its layer; a `contested` element inside a tension with answer `open` is consistent by construction |
| the portrayal counting a violation twice (tensions §14) | the portrayal reads element judgements only; a violation is not an extra vote |

## 3. What each layer records and reads

### Step 0: `central_conflict`
Unchanged (`3_judgements.md` §3.5): one sentence, written on first reading the dossier, before any
list. It moves to the facts layer, since it is written before the facts.

### Step 1: facts
Unchanged. The fact coders stay blind to the lists of conflicts and prototypes, and every slot
stays answerable by a coder who has never heard of a tension (`1_foundations.md` principle 7).

### Step 2: conflicts
- **Reads:** the dossier and the coded facts.
- **Records:** every entry of `6_tensions_and_violations.md` Part II (§12), with the work's view
  (the creators' view, `1_foundations.md`) read here: whether the work grants both sides or
  condemns one, the answer, `borne_out`.
- **Evidence:** each entry cites the facts it rests on (action numbers, relations) and dossier
  sentences. This replaces the computed track as the way a result is traced to coded facts.
- **Who:** two analysts per work, independently, and an adjudicator where they disagree, as the
  tension analysts now (`4_analysis.md` §3.2). New: they read the fact coding.

### Step 3: judgements
- **Reads:** the conflict entries, the facts and the dossier.
- **Carried over from the conflicts** (pre-filled, then confirmed or overridden):
  - in a moral violation, the violator's act `condemned` (the victims carry nothing);
  - in a moral tension, the acts and participants of each pole by the answer (the endorsed pole
    `endorsed`, the other `contested`, since the work grants both goods, and `condemned` only by an
    override when the work condemns the act itself; `open`, `compromise` or `tragic` → `contested`);
  - for a scientist who bears both poles, `contested`.
- **Judged from the facts** (as now): the rest of the minimum set (`3_judgements.md` §3.1: the
  actions that end a participant's story, harmful acts by protagonists and antagonists, the
  protagonists and antagonists) where no conflict covers them; `fate_earned`; changes during the
  story.
- **Derived:** `science_valence` and the portrayal (direction toward genetics × judgement, by tiers,
  unchanged); `heredity_stance`, `identity_stance` and `scientist_ethics` from the conflicts (§2).
- **Override:** the analyst may override a carried-over judgement, with one line of reason, when an
  element clearly departs from its conflict ("good science, bad scientist"). Every override is
  listed for the curator: it shows where the element and the conflict part.

### Shared ground, in `1_foundations.md`
The creators' view: what we are after is the creators' view of the conflict, rarely explicit but
reflected in the work (how it frames the conflict, how the conflict ends, how the sympathetic
characters fare); the cues it is read from (today's judgements §2); the evidence rule; never the
analyst's own view. Both documents point to it.

## 4. What this changes in the current design

This proposal reverses two decisions of `1_foundations.md` and `4_analysis.md`. They need the
curator's explicit decision.

1. **The order of inference.** Principle 7 builds three layers of rising inference: facts (low),
   judgements (medium), tensions and prototypes (high), with tensions as *results of the analysis,
   never coded labels*. Here conflicts become the second layer and an input to the judgements.
   They stay results of interpretation, but they are now part of the coding. Principle 1 of
   `6_tensions_and_violations.md` §8 ("never coded labels") and `4_analysis.md` §3 are rewritten.
   Prototypes stay results of the analysis.
2. **Blindness.** Today the judgement analysts never read the tension list, and the tension
   analysts never see the codings. Here the conflict analysts read the facts, and the judgement
   analysts read the conflicts. Kept: the fact coders stay blind; `central_conflict` stays blind.
3. **The computed track** (`4_analysis.md` §3.1) loses its point as a check on the conflicts if they
   are already read from the facts. Two options: drop it, or keep the rules over the **facts only**
   (no judgements, since the judgements now come after) as a flag for entries the analysts may have
   missed. The discovery track (matrix decomposition) is unaffected.

## 5. What is lost, and the checks that stay independent

Layering gives consistency by construction, so the layers no longer check each other: a tension
can no longer be confirmed by judgements made without it. Four checks stay outside the chain:
- **`central_conflict`**, written blind, compared with the entries (`4_analysis.md` §3.3);
- **two conflict analysts per work**, with α per entry, as the reliability of step 2;
- **`analyst_reading`**, the analyst's own reading of the portrayal, never changed by the derived
  value (`3_judgements.md` §4);
- **the overrides** in step 3, which show where carried-over judgements fail.

## 6. Validation

The derived portrayal was validated under the current order (17 and 16 of 18 on the pilot; 10 and
11 of 20 on stage 1). A new order needs a new check. The trial (decision 15 of
`6_tensions_and_violations.md`) can test both: the conflicts by agreement between two analysts,
and the portrayal against the site and the analysts' readings, on the same works.

## 7. Documents to rewrite once this is approved

| Document | Change |
|---|---|
| `1_foundations.md` | the document table and the passes in layer order; principle 3 (facts and judgements apart: kept) and principle 7 (the new order of layers); the creators' view as a shared section |
| `2_facts.md` | `central_conflict` moved here from the judgements (step 0) |
| `6_tensions_and_violations.md` | §1.4 shortened to a pointer to the foundations; §8 principle 1 rewritten; §12 adds the evidence citations; §14 becomes a section on what the judgements carry over |
| `3_judgements.md` | §1–2 shortened to pointers; §3 rewritten (carried over, judged, derived, override); `heredity_stance`, `identity_stance` and `scientist_ethics` derived; split into a framework part and a part for the coders, as the tension document |
| `4_analysis.md` | §3 rewritten: conflicts are a layer of the coding; the computed track dropped or kept over facts only; blindness |
| `runs/archive/codification/pilot/` sheets and formats | rewritten from the new Part II of each document, after the trial design |

## 8. Decisions for the curator

1. Adopt the layered order (facts → conflicts → judgements), reversing principle 7's order and the
   blindness of the judgement analysts.
2. The conflict analysts read the fact coding as well as the dossier, and cite facts as evidence.
3. The computed track: dropped, or kept over facts only as a flag.
4. `heredity_stance` and `identity_stance`: derived from the accounts as in §2, or retired.
5. `scientist_ethics`: derived from the entries as in §2, or dropped.
6. One term for the shared principle: "creators" or "makers".
7. `central_conflict` moved to the facts layer.
