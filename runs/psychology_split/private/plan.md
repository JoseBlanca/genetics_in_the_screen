# Psychology split by what it does: plan, fixed before any coding

2026-12-29. Not for coders. Jose approved the split the same evening; the full round waits until he has seen the pilot and the new rules. The settled codings are not touched.

**Question.** As for psychiatry (`runs/psychiatry_split/private/plan.md`): is a bad portrayal about care itself, or about experiments and the use of power? Same four kinds, same rules of judgement at the start (six more were added after the pilot, below), same coding (two blind Opus coders, a third reader where a value differs).

**Works.** `runs/mind/psychologists.json` (90), less the two works found out of scope, the four that psychology does not drive, and any without a settled psychological act. Built only when `run_u` is settled.

**Pilot.** 10 works drawn at random within four groups of coded facts (seed 20261240): 3 with experiments, 3 with other ends, 2 without consent, 2 with none of these. Its shares estimate nothing.

**New in the sheet, for Jose to confirm after the pilot:**
1. Acts on the mind by people of other professions, not in the name of psychology, are not judged. This follows his decision on the list.
2. A study with volunteers is always an experiment, whether they agree or are deceived.
3. Tests go by their end: helping, selecting people, or learning.
4. Questioning or testing somebody for the police or a court is other ends; profiling somebody never met is no act on a patient.
5. Love or sex between therapist and patient is other ends when it uses trust or power, without saying that the work condemns it.
6. In group, couple and family therapy, an unwilling member makes it also imposed care.

**Comparison.** Kind by kind with the psychiatry split, whose sheet has the same rules of judgement. The overall value of psychology is compared with the original value of psychiatry, not with the common rule's.

**Cost.** About 0.65 million tokens for the pilot; about 6 million in all.

## After the pilot (2026-12-30, before the main round)

Confirmed by Jose ("yes to all six, run the full round"): (1) a patient deceived within a treatment they accepted is `imposed_care` until they know the truth; (2) a grudging patient is `care`, unless somebody with power
over them makes them go; (3) a suicide not prevented counts against care only when the work blames the counselling; (4) impostors are judged, under `other_ends` when the story gives reason to doubt that they mean to help;
(5) acts of other professions, not in the name of psychology, are not judged; (6) the rules on volunteers, tests, police and court, love, and groups, as above.
Clarified by the session: whose end decides when one orders and another acts; an impostor who means to help; hiding or telling to protect oneself; what is said in a session; care by an unknown profession; a character's opinion; a kindly
portrait with no result. These rules are not in the psychiatry sheet, which matters when the kinds are compared, above all (1) and (2) for `care` against `imposed_care`.
The pilot's sheet: `sheet_pilot.md`; its results: `pilot_results.md`. The pilot's ten works are coded again; only the main round is used in the result. Expected: about 4 million tokens.
