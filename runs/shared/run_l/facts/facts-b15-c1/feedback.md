# Feedback, facts-b15-c1

## (a) Rules that were unclear
- **Contested agency** (Glass Garden, "It was the tree... who killed him. The water took him" against the news of a murder). The sheet gives slot values for `nonvolitional`, `instinctive` and `none`, but not for `contested`: purpose, motive and success were written `not_stated`, and `defies` `not_applicable`.
- **Declining what one wrongly takes for a treatment** (Diamantino, "I don't want to continue treatment with Dr. Lamborghini"). "The act declined" is an experiment for the doctor and a treatment for him. Coded `use`, stopped. As the refusal is then overridden, it also stands as `defies: refusal` on later acts.
- **A stopped project with no stated end** (Diamantino, "GENETIC TRANSFER FAILED"; Unit 42, the operator charged). A7 asks for a `halt` when the story ends a project, but the sources tell only a failure, a death or a charge. No `halt` was coded; a doubt was.
- **A relative who ends a patient's life** (Unit 42, "I let her go"; Sam and Camille). The enrichment calls it the edge of `medical`; the sheet speaks only of doctors. Coded `medical`.
- **A clone of a virtual being** (LX 2048, Maria). The story says cloning, but there is no original genome. Coded `cloning` and `unexplained`.
- **`practice_status` with an unnamed maker** (Corporate Prey, "has been genetically modified"). The sheet says that an unnamed person is a human agent; the validator warns that there is none. The value was kept.

## (b) Values needed and not in the lists
- `trait`: a designed **dependence** on a substance (Corporate Prey). `lifespan` was used; proposal written.
- An outcome of death whose victim is uncertain (LX 2048, the final fight): no `contested` valence or patient. Left with no outcome and a doubt.

## (c) Where the sheet did not decide, ranked
1. Which twin is the patient when the final twist contradicts the earlier account and the sources do not spell it out (Unit 42): follow the DNA (chosen) or the first account.
2. Whether acts known only from an unreliable character's words are actions (Glass Garden, the cells given to Jung and to herself).
3. `care` or `use` for a secret operation that treats and studies (Unit 42).
4. Whether clones that are announced, and to which genes are to be "transferred", exist (Diamantino).
5. Whether a rebellion against a regime that rests on genetics is on the thread when something else sets it off (Corporate Prey). Left out, which leaves two actions and `coding_basis: thin`.
6. `access` when a benefit for all rests on beings made for work (LX 2048).

## (d) Units too thin to code
None: no work is coded in units. Corporate Prey as a whole is thin (setup only; no source tells the middle or the end).

## (e) Minutes per work
Approximate, from the clock at each validator run; the works overlap, because the next files were opened while the previous work was being validated. The first includes reading the sheet.

| Work | Minutes |
|---|---|
| tt6462750 Glass Garden | 2 |
| tt6522668 Diamantino | 1 |
| tt6855372 Unit 42 "Connectée" | 1 |
| tt7400998 LX 2048 | 1 |
| tt7638994 Corporate Prey | 0.5 |

## Remaining validator warnings, left on purpose
- tt6855372, action 1: the bodily harm of the inherited disease is suffered in the story.
- tt7638994, action 1: `practice_status` with an unnamed human agent (see a).
