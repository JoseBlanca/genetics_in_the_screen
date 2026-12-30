# Sheet: how the work portrays each treatment

`treatments.json` lists the treatments of the work: the remedy, whom it is meant to help and the acts it is made of. Judge **each of them, and nothing else**: not the profession, not the people, not the rest of the science in the story.

**How does the work, from its makers' point of view and for the audience of its time, portray this treatment?**

| Value | When |
|---|---|
| `positive` | the good clearly outweighs the bad |
| `negative` | the bad clearly outweighs the good |
| `mixed` | both have real weight, the smaller at least about a third |
| `neutral` | it is shown, with no notable good or harm and no view of it |
| `cannot_tell` | the files do not show how it is presented |

- **No feature decides by itself:** that it cures or fails, is new or usual, is wanted or forced, or that somebody else pays for it. Ask what the work makes of it.
- Harm and good count when they come from the treatment, whoever has them, blamed or not, and weigh as much as the work makes of them.
- What those the story backs say of it counts, and how the story ends for it. When the ending reverses the rest, the ending prevails, unless the work still values what came before; then `mixed`.
- `neutral` is never for missing evidence, `cannot_tell` never for a hard choice.
- Never correct the work by today's view, nor by whether its science is right.

**Second answer, `without_cost_to_others`:** the value if you leave out whatever others lose for it. Often the same, never worse.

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
