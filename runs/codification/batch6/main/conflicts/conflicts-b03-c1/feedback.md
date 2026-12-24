# Feedback, conflicts-b03-c1

## (a) Where the sheet was unclear or forced a choice

- **M2 against M7, two against one (tt0709000).** M2 comes first and asks whether the goal would fail
  without the being. Read literally, Tuvix gives MT-C1, since the two men can only be restored out of
  him. §6.3 ("favoured / counted / used") points to MT-B3 when the work dwells on the count. I followed
  §6.3. The key could say which of the two prevails.
- **K7, a step that is itself a grave harm (tt0723375).** Turning Neil into a dinosaur only serves to
  steer him, but it is a grave bodily harm with its own outcome. I kept it as a separate MV-welfare.
  "Grave harm" has no example of a bodily change that is reversed.
- **K3, a hereditary disease that began in someone's act (tt0119279).** Eva's inbreeding is a wrong with
  named agents, and centuries later the disease works as a force without a will. The sheet does not say
  whether the old act rules out the NV. I coded both.
- **NV `outcome` (tt0119279).** There is no value for an outcome the sources do not tell. I used
  `no_ending`, which strictly means that the story leaves it pending.
- **Genetic thread, pathogens (tt0623974).** §3 speaks of a "made virus". The work never says that
  X 99 was made or altered. I took it as on the thread because the dossier and the facts count it so.
- **§6.2, "a made threat → MV-welfare by its makers" (tt0623974).** The violator is a seller, not a
  maker, and the danger never comes about. I coded MV-security.
- **AC-H1, premise or issue (tt0120611).** Blade's origin is a stated premise, but his struggle with the
  inherited thirst runs through the story. I coded nature against will.
- **What a kind is (tt0120611).** "A new race" against "just infected" is a claim K2 lets in, but no AC
  code fits it.

## (b) What the fact coding lacked

- **tt0623974:** the planned sale of X 99 is not an action. MV-security has `acts: []` and rests on
  action 3 and a dossier quote. Guidell's lies to the detectives are not coded either, so there is no
  MV-knowledge.
- **tt0723375:** the attack on the City (action 6) has no harm outcome, and action 7 names Chairface
  alone although the dossier gives the plan to three villains. I listed all three as violators.
- **tt0709000:** no act shows Kes defending Tuvix's life, though she says he does not deserve to die.
  I coded the MT-D1 as `opposition`, not `dilemma`.
- **tt0119279:** the end of the attacks on the islanders is not told. The motives of Lexi's refusal
  (action 13) and of John sending Kathleen away (action 18) are `not_stated`, so I opened no MT-A2 or
  MT-D3.
- **tt0120611:** the motives of Frost's bite on the mother and of Quinn's on Webb are `not_stated`.

## (c) Minutes per work

Not measured per work: the five were read and coded together, not one after another. The whole run took
about 3 minutes by the clock (14:13 to 14:16), so less than 1 minute per work on average.

The reference check in `scratch/build.py` and `codify.py check` report no errors.
