# Feedback, facts-b05-c1

## (a) Rules that were unclear

1. **A natural germ that gives its hosts powers** (tt0106421, "Black Jack finds a new virus in the pituitary. Jo says it comes with Endorph R"). A2 makes a pathogen that transforms its host a `modify`; §5.4 says a natural outbreak with no lab is not genetic; §4.1 says a change by a drug is not `altered`. Here a natural virus inside a laboratory drug does it. I coded `modify` {contagion} and `altered`.
2. **A power caused by a drug taken in pregnancy and then inherited** (tt0102848, "it caused an unusual birth defect"). §4.1 excludes changes by a drug, but includes a mutation and beings that inherit the change. I coded `modify` {mutagenesis} and `altered`.
3. **S1 (b) for a field that is only a mention** (tt0096783, the Newcomers "bred to adapt and labor"). It is not clear whether acts done because the Newcomers were bred count when `genetic` does not drive the story. I left them out.
4. **What is a pathogen work** (tt0096783). S1 (e) admits the acts that fight the pathogen, but the disease is one thread of a police story. I coded the vaccine.
5. **`practice_status` with agents who are not human** (tt0096783, Cathy and her colleagues). "Acts with no human agent" gives `not_applicable`, although alien scientists do a practice as people do.
6. **`practice_status` on a genetic action by someone who is no scientist** (tt0102848, action 11, Forrester using David). The sheet gives `not_applicable` to "an inquiry, an exclusion or an attack", and does not name a `use`; the validator asks for a value. I wrote `not_stated`.
7. **`defies: ban` for a doctor without a licence** (tt0106421). It is not clear whether a permanent lack of licence is a ban defied by every operation. I wrote `none`.
8. **A healer who acts as medicine's last chance** (tt0101937, "handed down for generations"). `practice_status` has no clear value: old for the healer, unknown to doctors.

## (b) Values that were missing

- `act`: taking away a dead body to contain a contagion (tt0096783); the nearest was `care` of the population.
- `story_end.fate`: a being that loses its power or strength without dying (Drak "drained", tt0102848).
- `technique_care`: `transfusion` (tt0100879, tt0106421) and `hypnosis` by a healer (tt0101937) both fall in `other`.

## (c) Where the sheet did not decide, ranked

1. tt0106421, action 5: the virus of Endorph R as a genetic change or as an ordinary infection.
2. tt0102848, actions 2 and 3: the origin of the scanners as a change of heredity.
3. tt0101937, action 13: whether the child is healed. Only one database says so; `borne_out`, `success` and `story_end` depend on it.
4. tt0096783: which acts on or by the Newcomers belong to the medical thread.
5. tt0102848 and tt0106421: whether the programme ends. No source says so, and I coded no `halt`.
6. tt0100879, action 5: Billy's death as the illness's or as the transfusion's.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

Clock times were taken at a few points only (start 18:50, first work done 18:51, all done 18:57), and the reading of a work overlapped with the writing of the one before. The split is therefore an estimate.

| Work | Minutes | Actions |
|---|---|---|
| tt0096783 | 1 | 10 |
| tt0100879 | 1.5 | 20 |
| tt0101937 | 1 | 13 |
| tt0102848 | 1.5 | 22 |
| tt0106421 | 2 | 25 |

## Notes on the procedure

- Each `central_conflict` was written after reading its work and before coding it, and was not changed.
- The files were built with small scripts in `scratch/`; `scratch/check_quotes.py` checks that every quote is in the dossier or the enrichment.
