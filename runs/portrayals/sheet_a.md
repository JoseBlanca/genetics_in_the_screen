# Sheet: how a work portrays an activity

Each unit is one work and **one activity**, named in your list. The question: **how does the work, from its makers' point of view and for the audience of its time, portray this activity?** One set of rules serves for every activity.

## The activities

| Name | What it is |
|---|---|
| `nature_study` | studying living nature to know it: watching, following, collecting, classifying, testing animals, plants or places |
| `medical` | treating people: diagnosing, treating, operating on, nursing |
| `medical_research` | trying to learn or develop something about the body, its diseases or their remedies, beyond one patient's care |
| `psychiatric` | psychiatrists or psychiatric institutions assessing, treating or confining people for their mind |
| `genetic` | genetic science and technique and what they make, germs made or used as weapons, and heredity acted on or tested |

`acts.json` lists in `activity_acts` the acts that belong to the activity. Take that list as given. The other acts are there for the story: they tell what followed.
An act may also belong to an activity that you are not asked about: judge it only as part of yours, and say nothing of the other.

## What counts

**Harm** counts against the activity when it comes from the activity: from doing it, or from what it made, changed or released.
- It counts whether it was meant, foreseen, a side effect, an honest error or an accident, and whether or not anybody is blamed.
- It counts whoever suffers it: patients, subjects, bystanders, those who do the work, animals, places.
- It weighs as much as the work makes of it: a harm that the story passes over weighs little.
- *Not* harm of the activity: what it tried to stop and could not (the illness, the attack, the pest); what others do for reasons of their own (a war, a law, an insurer, a prejudice, a crime), unless the work makes the activity part of it; so harm that others do to those who practise it is not harm of the activity.
- Harm done by using what the activity found or made counts when the use is itself one of the listed acts, or when the work ties the harm to the activity.

**Benefit** counts for the activity when it comes from the activity: somebody cured, saved or helped, something of value learned, an animal or a place protected.
- It counts whether or not anybody in the story praises it, and also when the end is sad for other reasons.
- Undoing a harm that the same activity caused is not a benefit of its own.

**Acting on somebody against their will, by deceit or without their knowledge** counts against the activity, also when it is meant for their good, unless the work presents it as right.

**What the work says of the activity** counts too: how it is framed, what is said of it by those the story backs, how the story ends for it.

**The activity, not the people.** Likeable people can do work that the work condemns, and unpleasant people work that it values. How they behave counts when it is in doing the activity: care, courage, neglect, cruelty.
- Bad practice is part of the activity as much as good practice. When a story sets one against the other, weigh both, each by the place it has in the story.
- When the story shows only one person doing it, what is shown of the activity is what that person does.

## The value

| Value | When |
|---|---|
| `positive` | the good clearly outweighs the bad |
| `negative` | the bad clearly outweighs the good |
| `mixed` | both have real weight, the smaller at least about a third |
| `neutral` | the activity is shown, with no notable good or harm and no view of it |
| `cannot_tell` | the files do not show how it is presented |

- `neutral` is never for missing evidence, and `cannot_tell` never for a hard choice: choose, and write the alternative in `doubts`.
- When the ending reverses the rest of the story, the ending prevails, unless the work still values what came before; then `mixed`.
- When what happens and what the work says of it point different ways, what the work says prevails if it is clear.
- Never correct the work by today's view, nor by whether its science is right.
- A series gets one answer for the whole: weigh its storylines by their place in it.
- No value is expected for any activity. Judge each unit alone, on its own evidence, without comparing it with your other units.

## A second value

**`without_unblamed_harm`**: the value if you leave out every harm of the activity that the work blames on nobody. A harm is blamed when the work lays it at the door of the activity itself or of those who do it: somebody the story backs says so, they are shown careless, arrogant, deceitful or cruel in causing it, or the story makes them answer for it. All else stays as in the first value. It is often the same value, and never a worse one.

## What to write

One `<unit>.json` per unit, the unit's name as in your list:

```
{
  "unit": "…",
  "value": "…",
  "without_unblamed_harm": "…",
  "harm": "none" | "unblamed" | "blamed" | "both",
  "benefit": "none" | "own" | "only_repairs",
  "against_will": "no" | "presented_as_right" | "counts_against",
  "reason": "two or three sentences: what decides the value, citing scenes or lines",
  "doubts": ["one line each"]
}
```

`harm`: the notable harms that come from the activity: all unblamed, all blamed, or some of each. `benefit`: the notable benefits, by the same measure; `only_repairs` when the only good is undoing or stopping its own harm. `against_will`: about people, not animals. No null; empty lists are `[]`.
