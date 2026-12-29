# The main run: definitions and comparisons fixed before its results (28 December 2026)

Never for coders. Approved by the curator on 28 December 2026. Anything decided after the results are seen goes in `after_the_results.md`, with its date and what had been seen, and is called exploratory in the report.

**Known when this was written:** the pilot (60 works), two validations (30 different works), all inside the 416. So nothing here is a test on fresh data; the main comparison is given also without those works.

## Sheets
`coder_v3/standing.md`, `coder_v3/events.md`: section 7 of `results/validation2.md`, and, for points 2 and 3 of the curator's brief: `first_sign`, `first_break` (one line each, neutral), `break_dangerous`, `harm_after_break`,
`blamed_after_break`, `cannot_tell`. Their fingerprints are in `sheets.sha256`. The first two batches are read before the rest runs; if a sheet changes then, those batches are coded again and this file says so.

**The first two batches (28 December, read before the rest ran).** Format, evidence and agreement are good (recognised 0.83, breaks away 0.96, judgement of it 0.81, kappa). One gap: an escape from an enemy who has nothing to do with the
making or the use of the being counts like one from its maker or keeper (Rocket and the mutineers), and heroes are both recognised and cheered when they escape, so it could make P1 larger by itself. Added to the events sheet: `breaks_from`, and
half a line on `not_shown` in `break_dangerous`. The events sheet of the two batches is coded again; the first answers are in `main/superseded/` and are not used. Recognition is not touched. What was looked at: these 20 works, no totals of
the link between the two sheets.

## Who is coded
416 works of v1 with a made or changed being that is neither plant nor microbe, up to four beings a work. 42 batches in random order; separate coders for the two sheets.
- **First coding:** every work, both sheets.
- **Second coding**, both sheets: (a) batches 1 and 2, which are a random 20 works; (b) the 133 works where the settled coding has a being that breaks free or harms its maker; (c) works where the first coder of the main run answers
  `yes` or `attempted` to escapes, rebels, disobeys, refuses its function or harms its controller, for any being; (d) 60 works at random from the rest. Drawn after the first coding, mixed and in random order, so that no coder can tell why a work is there.
- Probability of a second coding: 1 in (b) and (c); in the rest, known: (20 random at the start, then 60 of those left). Nothing drawn from (a)–(d) together is treated as a simple random sample.

## Measures
- **Recognised (R1):** at least one of the six signs is `yes`. **Not recognised:** none `yes`, at least one `no`. **Unknown:** all `not_shown`. Chosen for its agreement (kappa 0.90) and because it was fixed first, before any link with emancipation was computed.
- **Breaks away:** escapes, disobeys, refuses its function or rebels, `yes` or `attempted`.
- **Endorsed:** `judge_breaking_away` = `approved`. **Not endorsed:** `condemned`, `divided` or `no_side`. Not endorsed is **not** condemned. `not_shown` is out of the main comparison and counted.
- **Person:** the settled `mind` = `person`. **Biologically human:** the settled `subject` = `human` (`human mixed` apart).

## Primary comparisons
| | Question | Computed as |
|---|---|---|
| P1 | Is the breaking away of recognised beings endorsed more often? | share endorsed, recognised less not recognised; first coders only; beings averaged inside each work, then works; 95% interval redrawing works |
| P1b | The same, for breaking away from a controller | P1, only beings whose `breaks_from` has `controller`; always given beside P1 |
| P2 | Is it recognition, or being a person, or being human? | P1 inside persons, inside those who are not, inside humans, inside those who are not; and the two groups that tell them apart: not persons but recognised, persons but not recognised |
| P3 | Can one story hold the four together: the danger of the breaking away, its endorsement, the condemnation of a later harm, and the blame on the maker or keeper? | counts of beings and works with each, each pair, and all; out of those where every part is shown |
| P4 | Does recognition come before the breaking away, or with it? | order of `first_sign` and `first_break`, judged by coders who are told nothing of what the two lines are |

**Rule for P2:** a group of fewer than 10 beings or 8 works is given as cases, with no percentage. If either telling-apart group is that small, the report says that recognition and personhood cannot be separated.
**No significance tests, no causal words.** An interval that contains zero is "not clear".

## Sensitivity, all fixed now
1. The other definitions of recognition: R2, R3, R4, R5, and the coder's overall judgement (`something` against the rest).
2. The first part of the story only (`at_first`).
3. `divided` counted as endorsed; `divided` left out; `not_shown` counted as not endorsed; the two extremes (all `not_shown` endorsed in one group and not in the other, and the reverse); without the judgements listed in `cannot_tell`.
4. Endorsed against condemned, if there are at least 10 condemned.
5. The second coders instead of the first, and both averaged, where there are two, weighted by the probability of being coded twice.
6. Without the works of the pilot and the validations. Only leading and supporting beings. Only escapes. One being a work, drawn at random.

## Reliability and what was missed
Settled escape = a being that breaks free by itself in the settled coding. New escape = `escapes` `yes`; also given with `attempted`.
Confirmed, rejected and new, by being and by work, raw. Missed by a first coder: works with no escape for the first coder and one for the second. Estimated for the 416 by weighting each work by one over its probability of a second coding; interval redrawing works inside each group.

**Frozen, 28 December 2026, 22:04.** The events sheet of batches 1 and 2 was coded again. `breaks_from`: 13 beings that both coders say break away, the same adversary for all as to controller or jailer. Agreement (kappa): breaks away 0.91, judgement of it 0.87. No other change. The remaining 40 batches start now.

**P4, fixed before the first coding was complete:** `coder_v3/order.md`, two coders, beings that break away (own acts) and whose first sign is an event; the two lines are called A and B at random. Signs that hold "from the start" count as coming before without a
judge, and are given apart, since they say that the being was somebody before it was made or changed, not that recognition grew. `first_break` can be a release or an accident when that comes before its own act.
