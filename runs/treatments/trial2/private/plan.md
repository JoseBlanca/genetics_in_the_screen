# Trial of the corrected sheets and of the third reader: plan, fixed before any coding

2026-12-30. Not for coders. Approved by Jose the same day, with the qualifications of `.agent_collaboration/R006_trial_reply.md` (about one million tokens; result to him before any main round).

**Question.** Can two blind coders use the corrected sheets alike in psychiatry, which failed in the pilot, and does settling by a third reader work? It estimates no difference between fields. Nine psychiatric works test feasibility; three others only show whether the sheets still work outside it.

**Works.** 12 (`works.csv`, drawn by `draw.py`, seed 20261255): 9 of psychiatry (3 coded earlier as helping, 3 with nothing coded, 3 with harm) and one each of medicine, psychology and genetics. Not in any earlier pilot, in my own reading, nor in the sample of R002.

**Coding.** Facts by two coders; a third reader for the works where they differ in the list or in a slot of a planned analysis; the settled list to two other coders for the portrayal; a third reader where they differ in the value. The third reader writes a full answer before seeing the coders' (`reveal.py` records its checksum). `../../round/` holds sheets, prompts and scripts.

**Pairing.** Shared acts plus shared recipients, best first; ties to the remedies with more words in common, then the lower number. What stays in doubt goes to the third reader and is reported.

**Bar, before settling,** in psychiatry and in the 12 works together: at least 80% of the treatments listed by either coder are paired; in the pairs, at least 80% agree on `benefit`, on `harm` and on what others pay (the worst of the three answers), each apart; and at least 80% of treatments have the same portrayal. With about 25 treatments one disagreement moves a share by 4 points: a narrow pass or failure settles little.

**Also reported:** agreement on every other slot; the works that needed a third reader and why; how often the third reader changed their own first answer; what the sheet did not settle; treatments that belong to the work's field but hold none of the acts listed earlier (by `care`, settled before anyone judged the portrayal); refused treatments; treatments in comparable circumstances and what excludes the others; portrayals by counts; measured cost, and the forecast for the main round.

**Cost.** About 1.0 million tokens at the pilot's rate (0.84 for the coders, the rest for third readers). `run.sh` stops before any stage that would take the total past **1.2 million**, or if a cost is unknown.
