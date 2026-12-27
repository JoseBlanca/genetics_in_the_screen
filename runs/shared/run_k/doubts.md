# Doubts and notes of this run

Not for coders.

- Evidence: 100 dossiers; every dialogue file is the one chosen for the list. tt0887596 (one episode): its file holds about six; only the first is used, by an estimated cut.
  tt21351740 is a whole serial with dialogue for its second half only, tt0302739 a two-part television film: both set up as films.
- Scope: 83 of 100 agreed. The session settled 15 of the 17 differences (`scope/rulings.json`); the curator settled tt1436562 (nature study only, no group) and tt7133280 (nature study relevant), 27 Dec.
- The field a work was drawn for is only a mention, by both checkers: tt0057328 (out of scope), tt0061334 and tt0840304 (in scope by another field). They are coded as
  what they are; for the analysis they are not works of the group.
- Rule doubts for a general revision: a mutation called so with no genetic words (tt0473105, tt0078350); an act before the story that is only spoken of (mention, or premise);
  `central` or `relevant` in creature films; lay first aid; nursing a weak animal; humans treated as animals.

## End of the run (27 Dec 2026)
- 99 works settled in `runs/shared/codings/`; every stage done, no failed agent. About 48.5 million tokens. tt0063442 replaces its medical coding (curator, 27 Dec; the old one is in
  git, `da937e2c`).
- Two works revised, no value changed: tt0227379 (an act of an antagonist left unjudged: added, `condemned`, direction 0) and tt6348138 (a clash given as carried).
- The two coders gave the same portrayal in 133 of 139 (work and field), 92 of 97 for `nature_study`; the other 6 differ by one step, none positive against negative.
- Rule questions raised by the adjudicators, for a general revision (nothing changed by hand, decision 14), most often first:
  - `nature_study` directions: is keeping, showing or claiming an animal an act of the study, or of ownership (tt0222355, tt0227379)?
  - Portrayal table without a row for: a finding the work ridicules while fond of the finder (tt0079718, coded negative); a measure shown as useless though well meant
    (tt0310851, negative); a study that only serves to solve a crime (tt8610126, neutral); one practitioner faulted among good ones: in the study itself, or for something else
    (tt0247932 mixed, tt0227379 positive); a villain of two fields condemned for one (tt0055058, neutral); giving up study for people's safety (tt27572862, mixed).
  - Do acts of a field that is only a mention have to be judged (tt0227379)?
  - The derivation check and `judgements.md` J4 may differ on a violator redeemed by later acts (tt6348138), and the check counts in the minimum set someone who becomes an
    antagonist only later (tt0227379): seen by the reviser, not checked in the code.
