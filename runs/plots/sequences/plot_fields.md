# Three plot fields read from the finished facts (2026-12-23)

Status: tried on 40 works and dropped as a separate pass (the curator, 2026-12-23): the event coding already marks the key
events and whose story it is. The facts sheet, the prompts and the codings were not changed.

**Purpose.** The facts say what happens, but not which actions carry the plot nor whom it turns on. A short pass
adds that, so that stories can be compared by their outlines.

**How it is coded.** After the facts are settled, a coder reads the dossier and the work's `facts.json`, and writes
a separate file. The facts are never changed. A work in units has one entry for each unit.

## 1. `central`: whom the plot turns on

The one participant whose making, difference, or fate the central conflict is about. In order; the first yes wins:

1. A being that people made or altered, or someone born different, whose fate or acts the conflict is about: that being.
2. A germ whose spread or cure the conflict is about: the germ.
3. A person whose choice the conflict is about, when there is no such being: that person.
4. None of these (a procedural investigation): `none`.

- It is not always the protagonist. In *Piranha* the heroes are two outsiders, and the central participant is the fish.
- Two beings on opposite sides: the one whose fate the ending settles. If it settles both, the one the story
  follows more. In *Watchers II* it is the dog, not the creature that hunts it. Write a doubt when unsure.
- A group that acts as one is one participant.

## 2. `turning_points`: the actions that carry the plot

The `order` numbers of three to five actions: the shortest list from which someone could still tell the story.

- One of them starts the conflict, and one settles it if the dossier tells the ending.
- In between, choose the actions after which things cannot go back to how they were.
- The making of the central being is included when the plot depends on it, also as backstory.
- Not included: warnings and speeches that change nothing, repeated attacks, and subplots.
- List them in the order of the story.

## 3. `missing_turns`: a turn that no action records

One plain sentence for each turning point that the facts do not have; an empty list when they have them all.
This counts how often the facts miss a turn, which has to be known before any action is added. A turn that an action
records in other words, or as an outcome of an action, is not missing.

## Examples

*A Number* (tt1010035). `central`: B2, the copy raised as the son. `turning_points`: 2 (the first son is copied),
5 (the copy learns that he is one), 11 (the first son kills him), 12 (the first son kills himself).
`missing_turns`: none.

*The Kindred* (tt0091343). `central`: AN, the creature. `turning_points`: 3 (it is made), 14 (the son finds out what
it is), 18 (it kills the rival), 19 (it is destroyed). `missing_turns`: "The creature gets out of control in the house."

## Format

{"imdb_id": "tt0091343", "entries": [{"unit": "not_applicable", "central": "AN", "turning_points": [3, 14, 18, 19],
 "missing_turns": ["The creature gets out of control in the house."], "doubts": []}]}

A script would check that every id and `order` exists in the facts, that there are three to five turning points (fewer
only with a doubt that says why), and that they are in story order.
