# What the correction of 28 December changes in the numbers

The exploration counted as "made or changed" everybody *affected* by an act of changing, also those only harmed or helped by the change of another. Corrected in commit
`2ec799c44`. v1 only. The manuscript (v2, 28 December) was read, not modified.

## In the manuscript: one number, by rounding
**Note of 29 December:** this was checked against the copy of 28 December (v2). The current manuscript does use the list of beings, in Section 5; the figures for it are in `main_results.md`, section 9.

That copy does not use the list of beings. But its six figures of intended and unintended harm come from `results/why_they_fear_us/v1/harm_problems/`, and
`code/harm_cells.py`, which makes them, reads "changed" in the same broad way. Run again with the corrected reading (`private/harm_cells_check.py`; unchanged, it gives the
kept table exactly):

| In the manuscript | Now | Corrected | Update? |
|---|---|---|---|
| Unintended harm, genetic research | 250 of 441 storylines, 57% | 249 of 441, 56% (56.7 to 56.5) | **57% to 56%** |
| Unintended harm, medical research | 54 of 89, 61% | same | no |
| Intended harm, medical research | 25 of 89, 28% | same | no |
| Intended harm, genetic research | 145 of 441, 33% | same | no |
| Intended harm, clinical practice | 13 of 98, 13% | same | no |
| Intended harm, genetic applications | 310 of 665, 47% | same | no |
| Unintended harm, genetic applications (in the counts, for Figure 1) | 348 of 665, 52% | 347 of 665, 52% | no |

The storyline is the baby of *ReGenesis* infected before birth: her mother counted as changed, so the mother's killing of the child counted as harm coming out of the genetic work.
Three rows of 1,816 change in all; the other two change no figure of the text. The remaining numbers (portrayals, warnings, monsters, weapons, property, intentions, institutions,
topics) do not depend on who counts as changed. **v1 was corrected and rebuilt on 28 December** (code `b98939c0c`, results `ab1954c69`).

What scientists do to beings (`deeds/`, `creation/`) was corrected too: 720 cases became 718, six changed, no conclusion moves (`deeds_correction.md`). The manuscript uses none of those numbers.

## In the exploration: what a manuscript would use if these results were added
| Result | Before | Corrected | Changes the reading? |
|---|---|---|---|
| Made or changed beings | 1,698 in 491 works | **1,643** in 491 | no |
| ... of these created / changed | 727 / 766 (no microbes) | 727 / **711** | no |
| Without microbes | 1,493 in 424 works | **1,438 in 423** | no |
| Same being used and out of control | 239 beings (expected 13%, found 19%) | **237** (expected **14%**, found 19%) | no |
| Works where both concerns are about the same being | 163 of 184 works with both | 163 of **183** | no |
| Its own escape, persons | endorsed 54%, condemned 6% (78 beings, 59 works) | same | no |
| Harm to its maker, persons | endorsed 29%, mixed 33%, condemned 35% (57 beings, 52 works) | same | no |
| Release by somebody else, persons | endorsed 52% | **50%** | no |
| Use condemned | 387 beings, 199 works | **382**, 199 works | no |
| Use condemned **and** own escape endorsed | 33 beings, 29 works | same | no |
| Use condemned **and** release by others endorsed | 59 beings, 42 works | **57, 41** | no |
| Either of the two | 89 beings, 61 works | **87, 60** | no |
| Escape endorsed and some harm it does condemned | 2 beings | same | no |
| Created against changed people, warnings of use, same techniques | clear difference | +12 points, −1 to 24: **no longer clear** | **yes** |

"Retaliation" is harm to its maker: the settled coding does not say why the being does it.
