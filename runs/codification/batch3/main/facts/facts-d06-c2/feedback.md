# Feedback, facts-d06-c2 (tt0965394 Sanctuary)

Order numbers are those of `tt0965394.facts.json`.

## (a) Rules that were unclear

- **An accident that alters a genome** (§5.2 "an accident" against A2). "caused the blood to contaminate the centipedes and mutated them" (tt1721660). The sheet puts the accident on the intentional act as an unforeseen outcome, but then no `modify` records the change. I coded both (93 `halt`, 94 nonvolitional `modify`).
- **Radiation from a disaster** (§4.1 `origin`, "bomb tests, radiation"; `variant_origin`). "a victim of mutation caused by the Chernobyl disaster" (tt1179693). It is not said whether a disaster that no one in the story causes counts as "a person's act". I coded `altered`, `induced`, with agent `none`.
- **`use` plus `modify` when an experiment changes genes** (§5.2, curator 2026-12-22). It is not said how much of a research aim makes an act an experiment. I split the Five's injection, Project Montana, Tesla's clinic, the Cabal's fights and Abby's parasite. I did not split Tesla's revived soldiers, Ashley's change or the Montana copies.
- **An inborn kind** (§3 S1 b). The series calls all abnormals genetic. I coded acts only where the story ties them to descent, DNA or an inborn nature.
- **A drug that suppresses an inherited trait** (§5.1 A2 and A3). "By suppressing your transformative DNA, she was suppressing your fertility as well" (tt2005937). Nothing says the genome changed. I coded `damage`, `by_heredity: yes`, technique `none`.
- **One operation that restores a patient and makes a being** (tt2089351, the larva). I coded a `modify` and a `create`.
- **`expression` with a nonvolitional agent.** The key asks what the agent predicted; the *Bad Seed* example uses `as_predicted` for an unknowing parent.

## (b) Values needed and not in the lists

No `proposals` entry was made; the closest values were used.

- `kind`: an intelligent non-human species native to Earth (the vampires). Used `supernatural`.
- `act`: ordering or urging a killing that is not carried out (Praxis on Will, 109). Used `argue`.
- `technique`: an energy device that reverses a genetic change (the de-vamper, 91). Used `not_stated`.

## (c) Where the sheet did not decide, ranked

1. Whether each experiment on people is one action or two (above).
2. What to do when a fact is given only by a fan wiki: Lazarus genetically engineered, Caleb as maker of the virus, Ashley's "dormant teleportation genes". I coded them, with doubts for the first two.
3. When the end of a genetic project is a `halt` if the story only kills its people. I coded no `halt` for the Cabal's hybrid project (81, 83 are `damage`).
4. The actions-per-unit target. Tesla's vampires (36) and Cabal (37) are above 15 per season on a plain count. I did not count protected actions apart.
5. How to order backstory across units. I used one story-world sequence for the whole work, so a unit's actions are not consecutive.

## (d) Units too thin to code

None. The thinnest is Ep S1E8 "Edward" (8 actions): the word gene is never spoken, and its genetics is one inference about inheritance and Henry's choice.

## (e) Minutes per work

- tt0965394: about 9 minutes, reading included.

## Validator

0 errors, 2 warnings, both left. Actions 16 and 19 give a born child a harmful built-in condition: Alexei's appendage and Edward's seizures are shown as suffered.
