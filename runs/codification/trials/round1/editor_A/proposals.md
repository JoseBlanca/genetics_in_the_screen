# Sheet A, round 1: rule changes for the curator

Part A lists rule changes, none of them applied: the sheet keeps the current rule until the
curator rules. Part B lists clarifications I did apply because I read them from a source; check
that each really is in its source. Part C is one point about the process. Works are named by id:
tt0029957 *La Bête Humaine*; tt0118480 *Stargate SG-1*; tt0598217 *Hawaii Five-O* "Three Dead
Cows"; tt0751137 *The X-Files* "Home"; tt0901230 *Dobie Gillis* "It Takes Two"; tt1232285
*Eureka* "What About Bob?"; tt1334260 *Never Let Me Go*; tt1645774 *I'm Not Jesus Mommy*;
tt21209692 *The Good Fight* "The End of a Saturday"; tt30327451 *The Marching Band*; tt3847626
*Code of a Killer*; tt3967856 *Okja*.

Proposals 1, 2, 6, 9, 10 and 14 caused disagreements between the coders in round 1, or would have
without the trial works in the examples, and matter most. The rest are gaps that both coders
filled the same way.

## Part A. Rule changes

### 1. When a side the work barely voices makes a tension and not a violation
- **Problem.** C6 says a tension needs "someone the work does not condemn" to argue or act for each side, or the loss of each shown as a loss. MT-C1 needs the user's claim to have "some weight". Neither says whether a premise, a normalised system, or an institution's formal line in a hearing grants a side.
- **Works.** tt1334260 (recipients' welfare: only a premise; both coders leaned to MV-dignity and followed the appendix example); tt0598217 (Kline's plan: MT-B3 only because of the example); tt21209692 (FDA: A1 MT-D1, A2 MV-welfare, a presence disagreement); tt3967856 (the ALF plan).
- **Options.** (a) Keep C6 as it is, a judgement. (b) A scene test: a side is granted only if someone the work does not condemn argues or acts for it in a scene, or the work shows its loss as a loss; a premise, a system's existence or an opponent's formal line does not grant it. (c) As (b), but sympathetic characters who work inside the system (guardians, doctors) count as acting for the user's side.
- **Recommendation.** (b): it is the reading both coders reached for and it can be checked against the facts. Note that under (b) *Never Let Me Go* comes out MV-dignity, against the design document's example (6 §4 MT-C1, §10 "Favoured, counted or used?"). Choose (c) if the curator holds that work to be MT-C1.
- **Source to change.** 6 §1.4 "A tension"; 6 §10 "MT-C1 or MV-dignity"; `1_foundations.md` "How each layer reads it".

### 2. "Waiting" when the institution argues for others
- **Problem.** 6 §10 "MT-B3, waiting": B3 "unless the cautious side argues for others", and also "an institution's procedure set against the persisters is MT-D1". An agency with an age limit for others' safety fits both.
- **Works.** tt21209692.
- **Options.** (a) B3 whenever the cautious side names others at risk (trial subjects, future patients); D1 only for a procedure with no such argument. (b) D1 whenever the cautious side is an institution. (c) Whichever the work dwells on.
- **Recommendation.** (a), applied after proposal 1: if the work grants neither side, it is a violation.
- **Source.** 6 §10 "MT-B3, waiting".

### 3. What counts as "on the genetic thread"
- **Problem.** Q1 and 6 §11 Presence require a pole or harm "carried on the genetic thread", with no rule for a non-genetic harm that launches a genetic plot or that a genetic act answers.
- **Works.** tt3847626 (murders solved by DNA); tt30327451 (leukaemia that launches a DNA donor search); tt1232285 (a poisoning whose unforeseen outcome is a mutation). Both coders included all three by following the fact coding.
- **Options.** (a) On the thread if the fact coding links it to a genetic act by `caused_by` (it causes the act, or the act answers it). (b) Only harms that are themselves genetic.
- **Recommendation.** (a): it matches what the coders did, and keeps the conflicts layer tied to the facts layer.
- **Source.** 6 §11 Presence; 6 §9.

### 4. Missing and overlapping vices
- **Problem.** The closed `vice` list (6 §2.3) has no vice for breaking a taboo or a forbidden union (incest), for taking a loved being away when the taker owes no bond, or for bureaucratic obstruction. It also leaves `lying` and `deceit` undefined.
- **Works.** tt0751137 (incest: A1 `desecration`, A2 `none`); tt3967856 (Okja taken: `none` from both; K: A1 `deceit`, A2 `lying`); tt21209692 (FDA: `neglect`, loosely).
- **Options.** Add `transgression` (breaking a taboo or a forbidden union) to the received order; add `separation` to belonging (with proposal 5); add `obstruction` to welfare, or leave it as `neglect`; define `lying` as a false statement and `deceit` as a false front or scheme.
- **Recommendation.** Add `transgression` and `separation`, define `lying` and `deceit`, and leave obstruction (`neglect` or `none` with a doubt) until more cases appear. Until then the sheet says: code the closest value and name the missing one in `doubts`.
- **Source.** 6 §2.3 table; 6 §12 `vice`; sheet appendix MV_NV.

### 5. A bond broken by someone outside it
- **Problem.** MV-belonging is "what kin, a partner, a group or a maker owes", so a stranger who tears a bond apart (taking a child or a companion animal) has no clear code.
- **Works.** tt3967856 (Mirando takes Okja from Mija: both coders chose MV-belonging with `vice: none`; A1 also asked whether it should be freedom).
- **Options.** (a) Widen MV-belonging to "a bond, broken by one who owes it (betrayal, abandonment) or torn apart by another (separation)". (b) MV-welfare (peace of mind). (c) MV-possession.
- **Recommendation.** (a), with the vice `separation` (proposal 4).
- **Source.** 6 §3.1 MV-belonging row; 6 §2.1 belonging.

### 6. MV `outcome` when the result is mixed, or the violators split
- **Problem.** `defeated` · `prevails` · `redeemed` · `no_ending` give no rule when one violator dies and another escapes, or when the victim is saved but the practice goes on.
- **Works.** tt0751137 (two killers shot, mother and son escape to breed again: A1 split by victim, A2 `defeated`); tt3967856 (Okja bought back, slaughter continues); tt21209692 (NIH liable, then appeals: A1 `no_ending`, A2 `prevails`); tt0598217 (the Army unpunished: A1 `no_ending`, A2 `prevails`).
- **Options.** (a) The end the work dwells on. (b) The state of the practice at the end (fact `practice_at_end`): it continues → `prevails`; it is stopped → `defeated`; the violator makes amends → `redeemed`. (c) The principal violator's fate.
- **Recommendation.** (b), with (c) as the tie-break when there is no practice. Both are in the facts, so coders can check them. `no_ending` only when the dossier gives no ending.
- **Source.** 6 §12 MV `outcome`.

### 7. NV `outcome` when the loss is foretold but not shown
- **Problem.** No line separates `lost` from `no_ending` when treatment has failed but the victim is alive at the end.
- **Works.** tt30327451 (A1 `no_ending`, A2 `lost`; not in the disagreement report but a real difference).
- **Options.** (a) `lost` only when the loss happens, or is stated as certain, within the story; otherwise `no_ending`. (b) `lost` when the story's last state makes the loss likely.
- **Recommendation.** (a): it is the stricter line and the easier to check.
- **Source.** 6 §12 NV `outcome`.

### 8. NV with no harming act in the fact coding
- **Problem.** A disease that is not hereditary and not transmitted has no action in the fact coding, so NV `acts` can only be `[]` and the harm rests on a dossier quote.
- **Works.** tt30327451 (both coders: `acts: []`, quote, counter-acts in evidence).
- **Options.** (a) Confirm `acts: []` with a quote (now in the sheet, read from E1/E2). (b) Ask the facts sheet to code such a disease as an act by a non-volitional agent, so that NV always has an act.
- **Recommendation.** (a) now, and pass (b) to the facts loop.
- **Source.** `1_foundations.md` five rules, rule 4 (evidence); `2_facts.md` (agents with agency `none`).

### 9. One entry or two: one set of violators, victims of different kinds
- **Problem.** 6 §9.4 keeps "another victim" in the same entry; 6 §11 Repeats allows a second entry for "two distinct conflicts, each with its own bearers and outcome". When the same violators kill a baby for its defects and kill lawmen to protect the family, coders split differently, and one MV `whose` cannot describe both sets of victims.
- **Works.** tt0751137 (A1 two MV-welfare entries, A2 one; this also caused the centrality disagreement).
- **Options.** (a) Always merge (§9.4 read literally). (b) Split when the acts serve different aims (purpose) the work stages separately; another victim of the same aim stays. (c) Merge, and let MV `whose` be a list.
- **Recommendation.** (b): the aim is a coded fact (purpose), and the split keeps `whose` and `outcome` meaningful.
- **Source.** 6 §9.4; 6 §11 Repeats; 6 §12 `whose`.

### 10. `whose`: missing values and which value wins
- **Problem.** The `whose` list is a union of lists that overlap (`made_being` cuts across `one_person`, `self`, `a_people`), and it has no value for "the fewer" when they are more than one.
- **Works.** tt0598217 (B3 pole 1: A1 `community`, A2 `strangers`; pole 2 `humankind` against `many`); tt3967856 (B3 pole 1: `one_person` against `made_being`); tt1334260 (MT-A2: `a_people` against `made_being`, and `a_people` against `self`).
- **Options.** (a) Add `few` for MT-B3 pole 1 when the fewer are more than one. (b) Precedence: the tension's own list first (MT-A2 pole 2, MT-C1 pole 2, MT-B3 as in part B); `made_being` only on MT-C1 pole 1, or where no other value applies. (c) Define the MT-A2 knowledge values: `one_person` = another person's knowledge kept from them (the kept secret); `self` = one's own choice not to know (a declined test); `a_people` = a group kept from the truth by others.
- **Recommendation.** All three. Under (c), tt1334260's students are `a_people`.
- **Source.** 6 §4 (pair table, MT-A2 situations); 6 §12 `whose`.

### 11. AC-G1 for animals the work treats as someone
- **Problem.** AC-G1's poles are `thing` · `person`. A made animal that the work treats as someone (fact `mind: sentient`) fits neither literally.
- **Works.** tt3967856 (both coders: `person`, read as "someone").
- **Options.** (a) Read `person` as "someone", as `dignity` already does ("a being with no will has it when the work treats it as someone"). (b) AC-G1 only for beings that might be persons in the full sense.
- **Recommendation.** (a): add the reading to the definition.
- **Source.** 6 §6 AC-G1; 6 §2.1 dignity.

### 12. AC-G2 when the original is long dead
- **Problem.** `copy` is "two beings at once"; a clone of a long-dead original (here, from a relic), where the question is whether the clone *is* that person, fits only loosely. `mind` ("continuing mind and history") does not name a soul.
- **Works.** tt1645774 (both coders: AC-G2, `mind` borne out).
- **Options.** (a) Widen `copy` to "a copy of another being, alive or dead", and `mind` to "the continuing mind, history or soul". (b) A new situation.
- **Recommendation.** (a).
- **Source.** 6 §6 AC-G2.

### 13. Mode with a bearer who argues only after the fact
- **Problem.** If a character argues for a pole only after the catastrophe, it is unclear whether that makes the mode `opposition` or `implicit`.
- **Works.** tt0118480 (Asgard: both coders chose `opposition`).
- **Recommendation.** Confirm that a bearer may argue after the fact (`opposition`). Low priority.
- **Source.** 6 §11 Mode.

### 14. A work that mocks a view without condemning it (mate choice by heredity, comedy)
- **Problem.** "Earned against given?" has two branches: the work condemns sharing by birth (MV) or grants it (MT-A1 or AC-H1). A comedy that mocks a belief in heredity has neither. MT-B1 also fits awkwardly when "my own" are children not yet born.
- **Works.** tt0901230 (A1 AC-H1 + MT-B1; A2 AC-H1 only: a presence disagreement).
- **Options.** (a) Mockery counts as condemnation → MV-esteem (discrimination). (b) A mocked view is neither: code only the account (AC-H1, with its `borne_out`), plus MV if the work dwells on a harm as a wrong; the mockery is the judgement layer's to record. (c) Code the choice as a tension (MT-B1 with `future_people`).
- **Recommendation.** (b): add a third branch to the test, "the work mocks birth's claim without weighing a harm: AC-H1 only".
- **Source.** 6 §10 "Earned against given?"; 6 §11 MV threshold.

### 15. Thin units in a series
- **Problem.** For units of one or two sentences, P2 ("condemns or dwells on the harm") and P3 ("scenes of their own") can hardly be tested.
- **Works.** tt0118480 (nine units; both coders coded the same seven entries, resting on villain framing).
- **Options.** (a) Generous: code when the dossier states the harm and who does it, with condemnation read from `narrative_role` (antagonist, a fact under C2), and note "thin unit" in `doubts`. (b) Strict: a unit with no resolution in the dossier gets no entry, or only NV and AC. (c) Code a thin series as one arc (the foundations' rule for "very many episodes with a one-paragraph dossier").
- **Recommendation.** (a): it keeps the units informative, and matches what both coders did.
- **Source.** `1_foundations.md` Units; 6 §11 MV, NV.

### 16. Missing `authority` values
- **Problem.** The closed list has no value for a school or other institution, a corporation, or society as a whole.
- **Works.** tt1334260 (a headmistress: `parent`; a medical system: `state`); tt3967856 (a corporation: `maker`).
- **Recommendation.** Add `institution` (school, hospital, agency, board) and `corporation`, and map "society" to `state` unless the curator wants `society`.
- **Source.** 6 §12 `authority`.

### 17. Plot facts reported only inside a critic's sentence
- **Problem.** P1 lets plot facts count "from any section", but evidence must never be a critic's sentence. Scenes reported only inside a critic's complaint sit between the two rules.
- **Works.** tt3847626 (Jeffreys's work against his family: both coders coded MT-D3 with a quote).
- **Recommendation.** Usable: quote only the plot part, never the evaluation.
- **Source.** `1_foundations.md` Evidence.

### 18. Centrality with several climaxes
- **Problem.** P8's "the climax is set in it" is unclear when a work has several set-pieces.
- **Works.** tt3967856 (MT-B3: A1 central, A2 secondary); tt0751137.
- **Options.** (a) "The climax" is the final confrontation of the genetic thread only. (b) Any climax counts.
- **Recommendation.** (a): it is a single point, so coders can agree on it.
- **Source.** 6 §11 Central or secondary.

## Part B. Clarifications applied in the sheet: check that each is in its source

1. "Examples illustrate; the tests decide": from 6 §8.1 ("the lists in Part I are references: examples to compare with what the work stages").
2. A person whose harmful acts the work gives to heredity (agency `instinctive`/`nonvolitional`) is the instrument of a will-less force, so NV: from 6 §12, NV facts ("agents with agency `nonvolitional`, `instinctive` or `none` whose harm falls on the victims"). Both coders coded tt0029957 this way.
3. An account may be "tested" by the story world, meaning an idea in the fact coding and its `borne_out`, with no character stating it: from 6 §9.1 "argued or tested" and 6 §12 AC-H1 facts ("the tested idea … and its `borne_out`"). Risk: an idea the fact coder built by inference (`built_to_test`) becomes an AC entry (tt0029957, tt30327451).
4. `whose` for MT-B3: pole 1 `one_person`, pole 2 `many`. Source: the 6 §4 pair "(one person's, or the fewer's) · (many people's)". Note that 6 §4 also says "in kinds B and D whose is relational"; for B3 I followed the pair table, which is more specific. Kind B and D poles otherwise follow the circles: me `self`; my own `kin`, `partner`, `group`; others `community`, `strangers`. Glosses for `self` and `a_people` are taken from MT-A2's situations.
5. NV `acts: []` when the fact coding has no harming act, with the dossier quote showing the harm: from E1/E2 (`1_foundations.md` five rules, rule 4, and Evidence). Proposal 8 asks for confirmation.
6. `situation: not_applicable` for AC-H1, and the "Defaults" table: from `1_foundations.md` principle 6 (sentinels) and the existing value definitions.
7. "No value fits: code the closest and name the missing value in `doubts`": from `1_foundations.md` principle 4, which says `proposals`. The conflicts format has no `proposals` field, so I used `doubts`.
8. The "Tension or violation?" test (C6 as a row) and the MT-C1 row pointing "some weight" to C6: from 6 §1.4 and 6 §10 ("Tension or violation?", "MT-C1 or MV-dignity").
9. "Waiting" row, "if B3 and D1 both fit, choose one and write a doubt": a holding instruction until proposal 2 is ruled. It adds no code.
10. E4, a thin unit noted in `doubts`: adapted from `1_foundations.md` Units ("marked thin in `doubts`"), which states it for a whole thin series.

## Part C. Process

- The design document cites four trial works as examples: *Never Let Me Go* (6 §4 MT-C1, §10), *Hawaii Five-O* (6 §4 MT-B3), *TMNT* (6 §4 MT-D2) and *Womb* (6 §4 MT-D4). trial_plan §4 says works the design documents cite are never round or held-out works. Either change the draw for later rounds, or replace those examples in 6 §4 and §10. In round 1, both coders followed the two examples that applied over their own reading of the tests, so α for those works is inflated.
