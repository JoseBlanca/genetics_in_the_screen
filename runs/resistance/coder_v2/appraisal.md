# Sheet: how the work judges an act, piece by piece

For each participant listed, an act is named. Say how the telling judges each side of it. What the telling itself holds, by how it frames the act and whom it puts in the right; not what a character thinks, and not what
you think.

`approved` · `condemned` · `divided` (some of both, or argued without being settled) · `no_verdict_shown` (the files tell it, and give no verdict of the work's; whether the work takes no side or the files leave it out need not be told) · `not_applicable`.
That a work does not approve is not that it condemns.

**General rules**
- Judge only from the files, not from memory of the work.
- **The sides are independent.** Somebody can be right to go against another and do it in a cruel way; a person the work despises can do something it approves of; a good person can do wrong.
- **A disaster is not a verdict.** That an act ends badly, or that people die, does not show that the work condemns it; it must hold it against whoever did it, as a wrong, a fault or a betrayal. In the same way a good result
  is not by itself approval.
- `no_verdict_shown` is a good answer: do not carry the answer of one side over to another. Two answers equally good: choose, and say so in `doubts`.

| Field | What is judged |
|---|---|
| `cause` | whether they have good reason to go against whoever has power over them, whatever they want and however they do it. `not_applicable`: the act goes against nobody with power over them |
| `aim` | what they want to bring about by it |
| `result` | whether what comes of it is held to their credit (`approved`) or against them (`condemned`). `not_applicable`: nothing comes of it |
| `act` | the act as a whole |
| `person_before` | the person or being, as presented before the act |
| `person_after` | the same, from the act to the end |
| `held_against` | list, what the work holds against them in this act: `going_against` (disobedience or betrayal as such) · `aim` · `means` · `result` · `nothing` · `not_shown` |

One `<case>.appraisal.json` per case:
```json
{"case": "c01", "cause": "approved", "aim": "approved", "result": "no_verdict_shown", "act": "approved", "person_before": "divided", "person_after": "approved", "held_against": ["means"],
 "evidence": {"cause": "...", "aim": "...", "act": "...", "person_before": "...", "person_after": "...", "held_against": "..."}, "doubts": []}
```
`evidence`: one short fact or quotation for each judgement that is `approved`, `condemned` or `divided`, and for `held_against` unless `nothing` or `not_shown`. `doubts`: a list of texts. No null.
