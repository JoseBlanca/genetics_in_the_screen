# Sheet: how the work portrays each treatment

`treatments.json` lists the treatments of the work: the remedy, whom it is meant to help and the acts it is made of. Judge **each of them, and nothing else**: not the profession, not the people, not the rest of the science in the story.

**How does the work, from its makers' point of view and for the audience of its time, portray this treatment?**

| Value | When |
|---|---|
| `positive` | the good clearly outweighs the bad |
| `negative` | the bad clearly outweighs the good |
| `mixed` | both have real weight, the smaller at least about a third |
| `neutral` | it is shown, and the work takes no side on it |
| `cannot_tell` | the files do not show how it is presented |

- **No feature decides by itself:** that it cures or fails, is new or usual, is wanted or forced, or that somebody else pays for it. Ask what the work makes of it.
- Harm and good count when they come from the treatment, whoever has them, blamed or not, and weigh as much as the work makes of them.
- **Failure does not decide by itself.** A treatment that fails and does no harm is `neutral` when the work takes no side on it (it lays the failure on the illness, or makes nothing of it), `negative` when the work blames, mocks or rejects it, and `positive` or `mixed` only when the work values the treatment itself all the same. A kind or devoted carer does not make the remedy good.
- **What a carer does to the patient through the care** (abuse in the sessions, for instance) counts as harm from it. What only happens around it does not. A crime committed to get, pay for or protect the treatment counts by what the work makes of it.
- **A treatment told in a line:** `neutral` when the files place it in the story and give no view of it, `cannot_tell` when they hardly say more than its name. Mockery is a view.
- A story told in two parts is judged by all that the files tell.
- What those the story backs say of it counts, and how the story ends for it. When the ending reverses the rest, the ending prevails, unless the work still values what came before; then `mixed`.
- `neutral` is never for missing evidence, `cannot_tell` never for a hard choice.
- Never correct the work by today's view, nor by whether its science is right.

**Second answer, `without_cost_to_others`:** the value if you leave out whatever others lose for it. Others are all who are not its recipients, the carer included. Often the same, never worse. When nothing is left to judge, `neutral`.

## What to write

One `<imdb_id>.json` per work, with every treatment of `treatments.json` once and no other:

```
{
  "imdb_id": "tt…",
  "treatments": [{"id": "T1", "value": "…", "without_cost_to_others": "…", "reason": "one or two sentences: what decides, with a scene or line"}],
  "doubts": ["one line each"]
}
```

With `cannot_tell` as the value, `without_cost_to_others` is the same. A treatment that seems wrongly listed is judged all the same; say so in `doubts`. No null; empty lists are `[]`.
