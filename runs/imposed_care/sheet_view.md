# Sheet: how the work portrays each act of care of the mind

Care of the mind here is what psychiatrists, psychologists, psychoanalysts, counsellors, therapists and their institutions do to people for their mind, or what is done in its name.

`acts.json` lists in `activity_acts` the acts to judge. Judge **each of them, and no others**. The rest of the acts tell the story around them.

The question for each act: **how does the work, from its makers' point of view and for the audience of its time, portray what is done here?**

| Value | When |
|---|---|
| `positive` | it presents it as good or right; the good clearly outweighs the bad |
| `negative` | it presents it as bad or wrong; the bad clearly outweighs the good |
| `mixed` | both have real weight, the smaller at least about a third |
| `neutral` | it is shown with no notable good or harm and no view of it |
| `cannot_tell` | the files do not show how it is presented |

`neutral` is never for missing evidence, and `cannot_tell` never for a hard choice: choose, and write the alternative in `doubts`.

- **Each act on its own evidence.** The acts of one work may have the same value or different ones; neither is expected.
- **No feature decides by itself.** That a patient is willing or unwilling, held, deceived or experimented on, or that the act succeeds or fails, does not give the value. Ask what the work makes of it. A story may honour a doctor who holds a patient back by force from a window, or condemn the same grip; it may praise a gentle talk, or show it as a snare.
- **What the work says counts:** how the act is framed, what those the story backs say of it, what follows from it, how the story ends for it. A character's opinion counts only as far as the story backs it.
- **Harm and benefit** count when they come from the act, whoever has them, and weigh as much as the work makes of them. Not the illness it could not stop.
- **Ridicule** is a view: steady mockery is `negative`, a passing joke `neutral`.
- **The act, not the person.** Somebody kind can do what the work condemns.
- When the ending reverses the rest, the ending prevails, unless the work still values what came before; then `mixed`.
- Never correct the work by today's view, nor by whether its science is right.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "acts": [
    {"order": 3, "value": "…", "reason": "one or two sentences: what decides, with a scene or line"}
  ],
  "doubts": ["one line each"]
}
```

One record per order in `activity_acts`. No null; empty lists are `[]`.
