# Task: choose the passages that tell a story up to one act

For each case, a participant of a work is named, with the acts of theirs that a fact list has (number, kind, and the source's words). Do two things.

1. **Choose the act.** The first act by which they go against somebody who has power over them (whoever employs, commands, owns, keeps, holds or rules them): refusing, disobeying, deceiving, leaving, exposing, fighting, destroying
   their plans. A small act of discontent that leads nowhere does not count if a later one breaks with them. If they never do, choose the act in which they most clearly deal with whoever has power over them, or else their
   main act. Prefer an act of the list; if none of the list is it, give `0` as its number.
   Name it in one neutral line: who does what to whom. No motive, no praise or blame, nothing of what comes of it.
2. **Choose the passages** of the files that tell the story up to and including that act: who the participant is, what was done to them and to others, what they know and say, and the act. Copy them **word for word**, whole sentences,
   in the order of the story, without the links in square brackets. Leave out everything that comes after the act or gives it away: later events, the ending, how they are remembered, what critics say of them, the
   words villain, hero and the like where they are a commentator's. If a sentence joins what comes before and after, copy only the part before, as far as it can stand; the copied part must be word for word too. Take all that bears on the
   participant's situation and reasons before the act, also when it is unfavourable or contradicts the rest. If the files tell little, the passages are few: never fill in.

One `<case>.json` per case:
```json
{"case": "c01", "action": 12, "act": "X takes the child out of the laboratory at night", "passages": [{"file": "files/tt0000000.md", "text": "..."}], "doubts": []}
```
