# Feedback, facts-b09-c1

## (a) Rules that were unclear
- **Events that may be imagined.** *The Dark Hours* (tt0402249): "How much of the cottage events happen is left to the viewer". The sheet has `contested` for agents, agency and origin, but nothing for an action whose reality is open. Coded as shown, with a doubt.
- **A recommendation for release.** *Borderline* (tt0315312): "She recommends the release of a patient". An assessment told to an authority: `discover`, `reveal` or `argue`? Coded as `discover` (`failed`) plus the `free`.
- **Which field of the mind for a "therapist".** *Hunger Point* (tt0335163): the settled fields say `psychological` (as §2.1 does for "therapist"), the enrichment says "mind, not stated". In *Borderline* the settled fields use `mind_not_stated` for "Lila's therapist". The two works are settled differently on similar evidence.
- **Acts by patients who run an asylum.** *Lunacy* (tt0407236): Murlloppe is a former psychiatrist and now a patient. §2.1 gives the field by the profession the story states; whether it still holds for someone dismissed is not said. Coded `psychiatric`.
- **`borne_out` when a treatment's claim is condemned but not tested.** *Lunacy*: the prologue rejects both methods, no event tests a cure. Coded `open`.
- **Killings around a therapy.** *Basic Instinct 2* (tt0430912): when a patient is a suspect, S1 ("only when they come from the treatment") does not settle whether the murders are on the thread. The victims tied to the doctor were coded, the dealer was not.

## (b) Values needed and not in the lists
- A mark on an action for "may not have happened in the story" (above).
- `technique_mind`: corporal punishment presented as treatment, art therapy, and the Marquis's staged burial all fall in `other`.
- No proposals were written in the files: the closest values served.

## (c) Where the sheet did not decide, ranked
1. *The Dark Hours*, actions 11-18: real or imagined.
2. *Basic Instinct 2*, who killed whom: `contested` with candidates in four actions.
3. *Lunacy*, punishments called treatments: `damage` or `confine`, not `care`.
4. *Hunger Point*, cause of death: the illness (agent `none`) after an overdose.
5. *Borderline*, whether Lila told Baikman to kill: he is the only agent.

## (d) Units too thin to code
None: no work in units.

## (e) Minutes per work
From the clock, including the reading of the dossiers: about 1 to 1.5 minutes each (first command 09:52, all five coded by 09:58). The first run includes a small helper script (`scratch/fc.py`). `scratch/quotes.py` checks that every evidence quote is found in the dossier or the enrichment once source tags are removed.
