# Feedback: judgements-b11-c1

## (a) The sheet

- **J4, a redeemed violator (tt27172918, tt2458948).** "Usually `condemned`" over the violating acts fits badly someone who did harm by an honest mistake. Émilie (EM) was judged `contested`. The starting value gives the `framing`, so `condemned` would make her a villain, which the episode does not do.
- **J4, a violator redeemed in one entry and not in another (tt2458948 GE; tt2788526 SL, DS).** The value is carried by the other entry alone, although the change comes from the redeemed one. It works, but an example would help.
- **§6, honest error (tt27172918).** The row "with nobody at fault, not condemned" and an MV entry with vice `neglect` pull apart for actions 3 and 4. I confirmed the carried `condemned`, because the episode lays the fault on Émilie.
- **§9 D5, hiding (tt27172918, actions 8 and 10).** The makers hide a past error, which gives `0`, and also protect the company's business, which gives `1`. The coded purpose has both (`evade`, `acquire`). I chose `1`.
- **§9 D2c against D7 (tt27172918, medical).** "Finding a diagnosis" is `0` and "examining to diagnose" is `1`. I read the test as `1` and the telling or hiding of its result as `0`. The sheet could say this outright.
- **§9, self-defence against one's own product (tt2674976, action 7).** D6 gives `0`; the appendix row on a maker destroying its product gives `-1`. I chose `-1`.
- **§9, practitioners.**
  - tt2674976: a layman who switches on a machine counts by the sheet's wording, against the enrichment ("not a practitioner").
  - tt2788526: made beings who dig for cloning material on their makers' orders are not foreseen. I did not count them.
- **§7, sacrifices (tt2458948, YU and MI).** `fate_just` for a free sacrifice is not covered. I used `unmarked`.
- **§6, an idea in a closing debate (tt2976472, ID).** The facts say `borne_out: open`, but the hero rejects the idea. I chose `condemned`; `contested` is the alternative.
- **§10, outcome against portrayal (tt2788526).** The two differ (`mixed` and `negative`), because the clones' help in the end counts for the outcome and not for the view of cloning.

## (b) Scientist descriptions

- Three to six sentences fitted every practitioner.
- Thin material: NERV (tt2458948), whose scientists and methods are not told; Elise (tt2674976), whose aim is not told; the militia (tt2976472), where who made the virus is not told; Shockwave (tt2788526), whose fate is unsettled and whose lines are partly attributed by inference.

## (c) What the facts or the conflicts lacked

- tt2458948: Misato and Yui die in action 11 but have no `story_end`.
- tt27172918: Maxime's exposure or arrest is not an action that ends his story, so he has no fate. The medical field rests on the same acts as the genetic one.
- tt2788526: Predaking's speech at the graveyard and his first refusal to help are not coded.
- tt2976472: Tooru Kai is a protagonist with no act as agent, so the evidence for the judgement is weak.

## (d) Minutes per work

The five works were read together and written in one pass, so there is no separate time for each. By the clock, about 3.5 minutes passed from the end of reading the first work to the clean check, under one minute per work on average; the reading of the sheet and of the first work came before that and was not timed.

The files were written by `scratch/build.py`, which also checks that every participant, action and entry cited exists. `codify.py check` reports 0 files with problems.
