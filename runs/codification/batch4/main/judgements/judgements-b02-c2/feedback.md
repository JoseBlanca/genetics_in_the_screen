# Feedback, judgements-b02-c2

## (a) The sheet
- **§9 D3, "it cannot work" → -1.** *Bee Girls*: Agar and Williams argue over whether a mutation can have
  been done, as the explanation of a crime. Neither proposes doing or stopping it. I coded 0 for actions 5
  and 6 and for the idea IM; read literally, D3 gives -1 for Williams and perhaps 1 for Agar. A line on
  factual disputes about feasibility would help.
- **§4, relations cited on a tension's losing pole.** *Hulk*: "DA partner_of LA" is cited as David's motive,
  so the marriage is pre-filled `contested`. I overrode it to `endorsed`. Relations cited only as a motive
  might carry nothing.
- **§5, compromise.** *The Bees*: the override to `endorsed` is for a compromise "the work celebrates". Here
  the hero argues for it and the answer is not told. I overrode action 18 and IN, but not Norman, Hummel or
  the bees.
- **§6, practitioner whose work brings disaster.** *The Bees*: it is not settled whether Norman's microwaves
  cause the mutation. *Blackenstein*: the disaster needs a saboteur. The rule does not say how to read
  either; I used `contested` for both makers.
- **§6, antagonist with no will of its own.** *Blackenstein*: Eddie is a person first and a brute later. I
  recorded the starting value and a change to `contested`.
- **§9, practitioner.** Unsure cases: the transformed women who help transform Nora (*Bee Girls*, counted);
  the businessmen (*The Bees*, not counted); Hummel, who gives up the breeding (counted, direction 0); the
  surviving Swafford (*The Clones*, counted).
- **§9 D5, a halt out of revenge.** *The Bees*, action 4: the villagers burn the station. The coded purpose
  (punish) suggests 0, the target suggests -1; I chose -1.
- **§10, `portrayal`.** *The Bees* was the hardest (`mixed` against `negative`), then *Blackenstein* and
  *Hulk* (`negative` against `mixed`).
- **§10, `weighs_people_first`.** Risking only oneself (David Banner) is not covered; I used `not_shown`.

## (b) Scientist descriptions
- Thin: the surviving Swafford and the military (*The Clones*), the transformed women (*Bee Girls*), the
  United Nations (*The Bees*), Malcomb's scientific side (*Blackenstein*).
- Three to six sentences fit everyone, but were tight for David Banner, Hummel and Norman.

## (c) Facts and conflicts
- No `story_end` for participants whose story a coded act plainly ends: VI (*Blackenstein*), ME and JU
  (*Bee Girls*), LA (*Hulk*), BO (*The Bees*). I gave them fates and a doubt each.
- *The Clones*: the clonings (2, 3, 9) have no harm outcome, so the main violations fall outside the
  minimum set.
- *Blackenstein*: the attempted rape (12) has no outcome because it was stopped.
- *Bee Girls*: no genetic act for Norstad, whose notes the work rests on; who devised the process is unknown.

## (d) Minutes per work
Not timed separately: I read all five works together and wrote the files with one script
(`scratch/build.py`). The whole task took about 5 minutes, so about 1 minute per work.
