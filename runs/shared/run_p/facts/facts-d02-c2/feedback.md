# Feedback, facts-d02-c2

## (a) Rules that were unclear
- **Protecting animals with force** (tt0167203, "Kuki and Paolo chase them off"; "the guards are drilled with guns"). §2.1 asks for a knowledge applied that can be named, but also lists "protecting ... a species or a place" as `nature_practice`. Coded as the field, because the settled story lists it.
- **Killing monsters** (tt0259685, the shrieker herd, the barrier, the potato gun). "Killing one dangerous animal or a monster" is out, but controlling a pest by what is known of it is in. A population of monsters falls between the two.
- **`practice_status` of an escape** (tt0313239, "the two escape"). The sheet says that acts by people who are no clinicians carry out no practice; the validator asks for a value on any act of a field. Written `established`, for the confinement that the escape ends.
- **`practice_status` of amateurs' study.** §5.5 gives `not_applicable` to an inquiry by someone who is no scientist, while §2.1 counts amateurs as doing the field. Used `not_applicable` for the amateurs' `discover` in tt0259685 and `not_stated` for Emanuele's keeping of snakes (`use`) in tt0167203.
- **`defends_nature` when the law and not a study is the reason** (tt0259685, the Endangered Species Act; Burt against the housing project).
- **Force-feeding a mental patient** (tt0313239): `medical` by what is done, `psychiatric` by where and why.
- **A veterinary mention with no act** (tt0167203): the settled fields give `veterinary` as a mention; the dossier says none was found.

## (b) Values needed and not in the lists
- An act for giving or handing over property (tt0460592, Kunju gives the keys to Ichamma): coded `halt`.
- An act for a recovery with no agent (tt0313239, the phobia that leaves by itself): coded `care`, agent `none`.
- An act for driving an animal away or luring it without harm (tt0259685, El Blanco): coded `use`.
- A `story_end` fate for someone who both loses and finds a purpose (tt0167203, Kuki): coded `loss`.

None was proposed as a formal term; each has a doubt in its file, except the luring.

## (c) Where the sheet did not decide, ranked
1. Which acts of protection or killing rest on knowledge of nature (tt0167203, tt0259685, tt0514236).
2. How much of a plot that only touches the field to code (tt0460592: the forged will drives the story and is off the thread, yet its deaths are coded as ends).
3. Whether cheating with animals on the way to sale is farming practice (tt0313239, the bloated cows).
4. `practice_status` when the technique is ordinary but the place makes it "impossible" (tt0313239, the waterless island: `unheard_of`; tt0460592, the rocky plot: `not_stated`).
5. Which act orders a service that turns out to be a fraud (tt0514236, the false disinfection).

## (d) Units too thin to code
None: no work is coded in units.

## (e) Minutes per work
By the clock, 8 minutes for all five (02:29 to 02:37), sheets and prompt apart. The works were partly written together, so the split is approximate: tt0167203 3; tt0259685 and tt0313239 about 1 each; tt0460592 and tt0514236 about 1 each; checks and feedback the rest.

## Notes
- `order` skips 13 in tt0313239 and 6 in tt0514236; the numbers are unique and in story order.
- Every quote in `evidence` and `evidence_extra` was checked by script to be verbatim in the dossier or the enrichment (`scratch/check_quotes.py`).
