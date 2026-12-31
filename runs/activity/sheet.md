# Sheet: how a work portrays genetic research, and how it portrays the application of genetics

For each work, two judgements, made separately:

1. **Research:** seeking to find something out about heredity or genes, by study, observation, test or experiment.
2. **Application:** using genetic knowledge or technique, or beliefs about heredity, to get something done: to cure, make, copy, change, select, breed, arm, sort or
   rule. It needs no laboratory: choosing who may marry or have children, or classifying people by descent, is application.

The question for each: **how does the work, from its makers' point of view and for the audience of its time, portray this activity?**

| Value | When |
|---|---|
| `positive` | the work presents the activity favourably |
| `negative` | the work presents it unfavourably |
| `mixed` | it gives real weight to both sides |
| `neutral` | the activity is shown and the work takes no side |
| `not_shown` | the work does not have this activity |
| `cannot_tell` | it has it, but the files do not show how it is presented |

`neutral` is never for missing evidence, and `cannot_tell` never for a hard choice: when the evidence points two ways, choose and write the alternative in `doubts`.

## Which acts belong to which

- An act that does both counts in both: a therapy tried on a patient to cure them and to learn whether it works; a being made to test a theory and to be used. List
  these acts in `acts_in_both`.
- What an act is done for decides, not the job of whoever does it, nor whether it happens in a laboratory. A scientist who makes a weapon is applying; one who makes a being to learn something is doing
  research. When the files do not tell the aim, judge from what is done and say so in `doubts`.
- **Trials on the way to a product** count as research too when something is tried on people, animals or other living beings to see what happens; then the act is in both. The word "experiment" is not
  enough: when nothing is tried to see what happens, making a product is application only, whatever the work calls it.
- **A product being developed with no trial shown** is application only, however long the work on it takes and even when somebody says that it is not fully tested.
- Telling, hiding or stopping something is by itself neither. It can be evidence of how the work sees either.
- It does not matter who does the act, nor how large its part in the story is. An activity seen only in the background is shown, and is usually `neutral`. A mere mention is not.
- Identifying a person or a kinship tie by a test is application; it gives no view by itself, only through what the work does with it.
- Changes with no human or other agent behind them (a natural mutation) are neither.

## How to judge

- Judge the activity as the work shows it: what it is shown doing, how it is framed, what is said of it by those the story backs, what follows from it, how the story ends for it.
- Not whether the people are likeable or mean well. A kind scientist can do work the work condemns; an unpleasant one, work it values.
- Not the outcome alone. Ask what the work makes of it.
- Harm done in an activity itself counts against that activity, whatever the intention, unless the work presents it otherwise: harm to those experimented on, or by a being that
  escapes an experiment, counts against research.
- Harm done by **using** a discovery counts against the research behind it only when the work blames the research. The same the other way round: the faults of an experiment
  count against the application only when the work ties them to it.
- **When the ending reverses the rest of the story, the ending prevails**, unless the work still values what came before; then `mixed`.
- A cure that only repairs what the same activity caused does not by itself make it `mixed`.
- Never correct the work by today's view, nor by whether its science is right.
- Judge each activity on its own evidence. The two values may be equal or different; neither is expected. Do not copy one into the other: each reason must cite what belongs to
  its own activity.
- A series gets one pair for the whole. When its storylines disagree, weigh them by their place in the series and say so.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "research":    {"value": "…", "acts": [orders], "reason": "two or three sentences"},
  "application": {"value": "…", "acts": [orders], "reason": "two or three sentences"},
  "acts_in_both": [orders],
  "doubts": ["one line each"]
}
```

`acts`: the `order` numbers, in the facts file, of the acts of that activity (`[]` when the facts have none, or for `not_shown`). An act in `acts_in_both` is in both lists. The reason says what decides the value and
cites scenes or lines. No null; empty lists are `[]`.
