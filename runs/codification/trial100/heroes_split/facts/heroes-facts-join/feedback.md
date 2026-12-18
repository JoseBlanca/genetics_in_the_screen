# Feedback, heroes-facts-join

## What made the join hard

1. **Ordering the backstory across parts.** The parts give years only for 1961, 1974 and 1977. Sylar's adoption, the triplets, Chandra's research, the Company's study and Jeremy's test had to be placed by the characters' ages and by `caused_by`. The sheet's rule (G6) is clear, but a split coding needs each part to record a date or an anchor for every backstory action ("year", or "before action X") so that the join can be mechanical.
2. **Time travel and the averted future.** Part A put the S1E20 future at the end of its unit. Part B put the 1991 scenes where the travellers live them. Strict calendar order would move a Volume One unit's actions to the end of the series and make `caused_by` point forward. I kept both parts' placements. The sheet needs a rule for actions in a shown future and in time-travel scenes. Parts A and B both asked for one.
3. **Base value against change across storylines.** Each part coded traits "from first appearance" within its own storylines. For recurring characters this gives three different bases, for example Mohinder's affiliation academia / corporation / independent and Angela's life stage adult / adolescent. I had to decide for each trait whether the difference is a change or a conflict. A rule for split codings would help: each part writes the value at the start of its storylines, and the joiner turns differences into `changes` at the storyline boundary. Most of the hand work went here (16 participants).
4. **Fixed traits that differ by how much each part saw.** Peter's expertise was lay in A and B and clinician in C. Nathan's origin was natural in A and C and engineered in B. Angela's genetic_status was none in A and trait_variant in B and C. The part that saw the key episode was right. Before coding, the parts could share a short list of recurring characters with the fixed traits agreed.
5. **Near-duplicate ideas.** Parts A and C each wrote a built-to-test "heredity decides who one becomes" idea (ID2 and ZR), and two other near pairs. The parts shared participant ids but not idea ids. Ideas the work is built to test should be agreed across parts before coding, as the participant ids were.
6. **Doubts that cite order numbers in free text.** I renumbered them by regex: "action N" in part A, and the 1000/2000 ranges in parts B and C. This worked because parts B and C used offset numbering. Part C sometimes wrote a bare number ("2006, Chandra's injections"), which only the offset made safe to rewrite.
7. **Per-unit action counts.** All six units are above the target of 15 (A 56, B 36 and 36, C 19, 24 and 18). Joining adds no actions but makes the total large (189).

## Minutes

About 19 minutes of wall-clock time (11:27 to 11:46): reading about 6, script and hand decisions about 10, log about 3.
