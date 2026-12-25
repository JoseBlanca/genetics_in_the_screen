# Feedback, facts-b01-c1

## (a) Rules that were unclear
- **An accident that changes a genome** (tt0239496: "Bleeding into the antifreeze. Well, maybe somehow their DNA got mixed up together."). §5.2 puts an accident on the act that caused it, but the inherited allergy needs a genetic action. Coded as a `modify` with agent `none`.
- **`expression` with no agent.** The slot asks whether the trait shows as the agent designed; `modify` with agent `none` has no design (tt0239496, actions 1 and 3). Coded `not_applicable`.
- **Freezing a living agent** (tt0063465: "Brought home and kept in cryogenic suspension"). Neither a treatment nor a detention. Coded `care`, purpose `preserve`.
- **A new personality given without asking** (tt0063465: "given a new identity and wakes up married"). `care`, `use` and `substitute` all fit in part. Coded `care`.
- **Acts of a field that is only a mention.** §2.1 says its thread is not coded, but an act on the genetic thread may also belong to that field (tt0238552: photographs and crime scenes to wake the killer's instincts). Coded once, with both fields.
- **Offspring of engineered beings** (tt0384833: "dozens of baby frankenfish hatch"). `origin` could be `altered` (inherits the change) or `engineered` (member of a made population). Coded `altered`.
- **`access` when a made being is a person and nobody else meets the practice** (tt0096425, tt0238552). "Made or bred for it" gives `imposed`; the *Jurassic Park* example gives `not_applicable`. Coded `imposed` when a made person is put to use.
- **`practice_status` with an unnamed human agent** (tt0096425: "the explosion was set deliberately, by unnamed people"). The validator warns that there is no human agent; the agent is human but `not_stated`, so the value was kept.

## (b) Values the lists did not have
- `kind`: a being made of lifeless matter (the snowman, tt0239496). Proposal `animated_matter`; coded `human`, `thing`.

## (c) Where the sheet did not decide, ranked
1. Accidental genetic change: an action of its own, or an outcome of the act that caused it (tt0239496, actions 2 and 3).
2. Remaking a mind without consent for the person's good (tt0063465, action 18).
3. Injecting a person to make them a carrier: `use`, `damage` or `free` (tt0063465, action 6).
4. A harsh stimulus used because of a clone's genotype: genetic by `by_heredity`, of the mind, or both (tt0238552, action 7).
5. `access` for made persons in a secret project (tt0096425, tt0238552).
6. `instinctive` or `intentional` for a creature said to reason but designed to kill (tt0096425, actions 8 and 18).
7. How far before the making to go for the original's upbringing (tt0238552, action 1).

## (d) Units of series too thin to code
None: the five works are films.

## (e) Minutes per work
From clock readings between validator runs, rounded; reading the sheets is inside the first.

| Work | Minutes |
|---|---|
| tt0063465 | 2 |
| tt0096425 | 1 |
| tt0238552 | 1 |
| tt0239496 | 1 |
| tt0384833 | 1 |

Note: the validator did not report or fill a missing `beneficiary` on an action with agency `not_stated` (tt0063465, action 14); it was written by hand.
