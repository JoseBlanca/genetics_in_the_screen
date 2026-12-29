# The standing, use and emancipation of made beings: design (never for coders)

Approved by the curator on 28 December 2026, after `runs/being_pilot/`. Written before any coder of this study ran. The settled codings in `works/` are not touched; the
manuscript is not touched.

## What changed since the pilot
| Problem | Change |
|---|---|
| "Something" included "only a danger", and the next question asked whether the escape is a threat | Standing rests on six signs (perspective, wishes, suffering, relationships, loss, welfare). Danger, villainy, ill-treatment and the work's approval are declared no evidence for either side. "Something" needs positive evidence; silence is `not_shown` |
| One coder answered both | Two sheets, `standing.md` and `events.md`, that do not mention each other's question |
| Before and after the escape | The standing sheet asks for the first and the last part of the being's story, and for the event with which it changes. It does not name the escape, which would tell the coder what matters. Whether the turn is the escape is read afterwards |
| Use ran together | Made for others, used, attempted, confined, able to refuse, what it answers: six fields |
| Loss of control ran together; a being never controlled could not be a threat | Nine kinds of event; `out_of_control_as` is answered for every being |
| One judgement for all | Separate judgements of the making, the use, the breaking away, the release, the harm to a controller and to innocents, plus consequences, danger, wronged, blamed |
| The mind | Dropped: the dossiers do not say. The coded mind of the facts is used instead |

## Validation (before the extension)
20 works: 12 of the pilot chosen because they were hard (listed in `make.py`), and 8 new ones drawn with a seed from works where the facts have a being that breaks free or harms its
maker. Three groups of coders, two independent coders each, two batches of ten works (12 sessions):
- **standing** only; **events** only; **joint**: both sheets, standing first.

**Reported:** agreement (percent, kappa) per question, and without the empty answers; how often each answer is missing; disagreements.
**Does joint coding inflate the link?** The link between `by_the_work` and `judge_breaking_away` or `out_of_control_as` inside one joint coder, against the same link across two coders (standing of one,
events of the other). If one coder makes them agree, the first is stronger. 20 works can show a large effect only.

**Rules fixed now**
- A question under kappa 0.6 is reworded and tried again, merged, or dropped, unless its answers are nearly all the same (then percent agreement and counts are given).
- A question missing in more than 70% of the beings to which it applies is reported as not supported by the dossiers, and is not analysed.
- Separate passes are kept if the budget allows, whatever the 20 works show, because they cannot exclude a moderate effect.
- The budget: the curator accepted about 7% of a week. A plan that costs much more goes back to the curator before it runs.

## The extension
v1 works with a made or changed being that is neither plant nor microbe (416 works in the corrected list), up to four beings a work: those with a larger part first
(protagonist or antagonist, then supporting, then minor), then those in more acts. **The 60 works of the pilot are coded again:** `by_the_work`, use and control are defined
differently, so the pilot's answers cannot be pooled. The pilot stays a pilot. The validation works are coded again too if a sheet changes after the validation; otherwise their answers enter.
Batch 7 (296 beings in 85 works) stays out, as an independent sample for later.

## Questions for the analysis (the curator, 28 December 2026)
A. Is a being regarded as somebody associated with its breaking away being approved, or shown as liberation?
B. Does it hold within kinds of being, above all animals and part-human beings?
C. Is the link stronger for narrative standing than for being biologically human, or than for the coded mind?
D. How often does a work condemn the use of a being and approve its breaking away?
E. How often does it approve the breaking away and condemn the harm that follows?
F. Does the purpose it was made for go with whether its rebellion is approved?
G. How often is the maker held responsible for the harm the being does?
H. How often is the same being both wronged and a danger?
I. How often is a refusal of its function approved when it does not physically escape?

For all: counts and denominators; missing apart from negative; per being and with one vote per work; intervals that redraw works; by the size of the part; counterexamples; no causal words.
**Main measure for A to C:** `at_first` (standing in the first part of the story) from the standing coder, against `judge_breaking_away` from the events coder. `by_the_work` is second, because it can
include what happens after the escape. Everything is exploratory: the pilot showed the link before this was written, on 60 works that are in the sample, so the link is given also without them.

## Ownership, appropriation, control (the curator, 28 December 2026, while the validation ran)
The three are different, and none implies another. The sheets were already frozen. What holds each:
| | Held by | Not held |
|---|---|---|
| Control | `controlled`, `confined`, `can_refuse` (its will taken away) | |
| Appropriation | `made_for` = `body_parts`; settled warning "taken from them", settled conflicts and the roles of the acts ("source") | Whether its body or capacities are taken is not asked for a being made for something else |
| Ownership | settled warning B4 (which the pilot showed to be missing in some works) | **No question asks whether somebody claims it as property.** `used` and `confined` are not ownership |
| Made to be used / used in fact / claimed later | `made_for_others`, `used`, `use_attempted` | When the claim comes, and by whom: read from the settled acts (`maker_and_user.py`) |

## Scientists (section 6 of the curator's brief)
Works where a practitioner refuses or turns against an institution, and has power over a made being. Found from the settled facts and practitioners, not from new coding. A comparison of how the work
judges both refusals. That a scientist may have a duty and a creation a right is an interpretation for the curator, not a finding and not an instruction to anybody.

## Blindness
Coders have no search and no shell but the checker, and are refused the folders with codings, results and this one (`launch_agent.sh`). `audit_reads.py` lists what each one opened. The coordination file, the
prompts and the sheets name no hypothesis.

## Second validation (approved by the curator, 28 December 2026). Written before any coder ran
**Works.** 20, two batches of ten; separate coders only, two for each sheet: 8 sessions. Ten of the first validation: those where some being was answered `something` or `not_shown`
(eleven; *Ben 10* left out for its length). Ten new ones, drawn with a seed to have beings that may be treated as something: animals, creatures, products used for their bodies, groups with a small part.
**This oversamples such beings on purpose: no share of these answers says how common anything is in the works.**

**The asymmetry is not the target.** The sheet changed because `something` could not be answered from a plot summary, not because it was rare. Whatever distribution comes out stays. The sheet is judged by agreement
and by whether the evidence given fits the answer (read by hand, all the `something` and a draw of the others).

**Recognition from the six signs.** Fixed now, before any answer, and none of them uses escape, danger, use or approval (nor `appears_as` nor `by_the_work`):
| Name | Recognised | Not recognised | Not known |
|---|---|---|---|
| R1, main | at least one sign `yes` | none `yes`, at least one `no` | all `not_shown` |
| R2, strict | at least two `yes` | at most one `yes`, and at least one `no` | the rest |
| R3, majority | more `yes` than `no` | at least as many `no` as `yes`, some `no` | all `not_shown` |
| R4, without the end of its story | R1 on perspective, wishes, suffering and relationships (`loss` and `welfare` left out, as they can carry the outcome) | the same | the same |
| R5, inner life | R1 on perspective and suffering | the same | the same |
| R6, score | share of `yes` among the signs answered, of at least two answered | | fewer than two answered |
R1 is the main one because it is the wording of the sheet. For each: the distribution, the agreement of the two coders, how it goes with `by_the_work` and with `told`. The link with the judgement of breaking away is given for
all six side by side, and **no definition is chosen or dropped by it**. `something` that `appears_as` only `danger` is also shown apart, since danger is the other half of the question.
