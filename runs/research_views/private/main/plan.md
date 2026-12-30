# R005 main round: fixed before any reading

2026-12-30. Not for readers. Approved by Jose the same day ("go ahead with the other works, yes"): the sheet corrected, a try on about 6 works, then 100 works, reasons only, about 6.7 million tokens. It follows the pilot (`../README.md`).

**Question.** In how many works about research does the work itself object to finding out as such, against the means, the making, the later use?

## The works

- **Frame:** the 414 works of R003's `cases.csv` with a research act. A work listed under genetics and medicine counts once, under genetics.
- **Taken for certain, 5:** the pilot's chosen works that are in the frame (*Renaissance*, *Another World*, *Planet of the Apes*, *The Fly Room*, *Son of Monarchs*). They were chosen for what they say about knowledge, so they stand for themselves alone (weight 1). They are read again with the new sheet.
- **Drawn, 95: 80 read now and 15 in reserve.** At random (seed 20261251) within field × portrayal, in proportion to the frame, at least one a cell where any is left. The reserve exists because the works drawn are longer than the pilot's: 100 would cost 8 to 8.5 million tokens, and Jose approved about 6.7. It is read only if Jose says so, and whatever the 85 show. Left out of the draw: R002's samples and the 16 drawn works of the pilot. Both had been drawn at random within field and portrayal, so within a cell the works left are taken to stand for the whole cell. The weight is the cell's works in the frame (without the 5, column `cell_frame`) over the cell's works read.
- **The same cells are used for the estimate.** The one neutral medical work was in R002's sample, so none is left: that cell is joined to the neutral genetic one.

## Reading

Two blind readers with the targets in opposite orders, and a third, who sees the packet and the sheet and not the two answers, when they differ on any of: `main_objection`, `main_approval`, `harmless_finding`, or whether there is an objection to finding out (voiced; backed). The settled answer is the one given by two of three; three different answers are `unsettled`, and are counted as such.

`about.json` names the research from the settled acts: who does what to whom, without outcomes, motives, agreement, conflicts or portrayal. Acts of hiding, stopping, confining and the like are left out of the list, unless nothing else is left.

## The try, 6 works

*Renaissance*, *Another World*, *Planet of the Apes* and three of the 80 taken at random. **Go on if** the two readers give the same `main_objection` in at least 5 of 6 and their feedback shows no rule that cannot be applied. The sheets are then not changed and the six count in the 85. If it fails: correct the sheet and try six others once; if that fails too, stop and ask Jose.

## Results, in this order

1. **First:** the share of works that back an objection to finding out (target or `also`), over all works, and among negative works. Interval: 95%, bootstrap within cells (seed 20261252, 10,000 draws); when no drawn work has it, the exact upper limit of 0 of n is given instead.
2. The share where it is the main objection; the share where it is only voiced; the same for `holding`.
3. The main objection over all targets, all works and negative works.
4. The same for approvals, and `harmless_finding`.
5. **Prediction** from the pilot stage, to be tested and not rebuilt: main objections are to `means`, `making` or `later_use` in most works with a main objection, and to `finding_out` or `holding` in fewer than 10% of all works.

Fields are described, not compared. Agreement (share and kappa) is reported for every answer. Counts stand beside every percentage.

**Stop for a decision** if the cost would pass 7.5 million tokens. All readers are one language model, and no person has checked them: every report says so.

## Added 30 December after the first try, before anything else was read

**The first try failed:** the same `main_objection` in 4 of 6 (*Renaissance*: `later_use` or `holding`; *Cyborg*: `means` or `making`). An objection to finding out, backed: same in 6 of 6; voiced: 5 of 6. 323,057 tokens. As fixed above, the sheet is corrected (`sheet_v2_1.md`, `sheet_v2_2.md`: a question for each pair of targets that both seem to fit, a definition of `central`, one entry for a point and its reverse) and tried once more on six others, drawn at random (seed 20261253) from the 79 not yet read. Same rule: 5 of 6. If it passes, those six count, and the first six are read again with the other works. If it fails, stop and ask Jose. The first six readings are used for nothing else.

**The reserve is read too.** Jose, 30 December, while the second try was running and before any of its answers was seen: "go ahead with the other 15 works". So 100 works count: 5 certain and 95 drawn. The 15 are read in the same way, only if the second try passes. Expected in all: about 8.5 million tokens with the failed try. The stop for a decision moves from 7.5 to 9 million.
