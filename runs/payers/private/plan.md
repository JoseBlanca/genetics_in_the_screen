# Who pays for the treatment: a second, blind reading. Fixed before any coding

2026-12-30. Not for coders. Approved by Jose the same day ("launch both tasks"). It tests the first reading in `runs/explore/treatment_outcomes/cases.csv`, made by one reader who knew the portrayals.

**Works.** The 39 genetic works whose therapy helps the patients without notable harm to them.
**Reader.** One coder per work, blind: no portrayal, no first reading, no word of what the answer is for or why these works were chosen. The sheet gives no example from a work. About 2.3 million tokens (5.2 MB of packets at 0.44 thousand tokens per kB, as measured in `runs/therapy/main`).

**Comparison, fixed now.** `payer` against the first reading: agreement in the four values, and in taken against the rest. Then the portrayal by the blind reader's `payer`, with counts and intervals.
**The blind reading replaces the first one** in what is reported; the works where they differ are listed and not settled by the first reader. Two sensitivity checks: only payers who are the source of the treatment (`role: source`), and only those who lose life, body or liberty.
