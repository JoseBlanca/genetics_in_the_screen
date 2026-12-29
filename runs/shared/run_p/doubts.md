# Applied knowledge of nature: the batch (run_p, and run_q for one work). Not for coders

Started on 28 December 2026 by the session, on the curator's delegation. Rules frozen before the evidence (`rules_frozen.sha`).

## Scope
- 86 of 100 agreed. The session settled the 14 differences (`scope/rulings.json`). Where the two checkers split on the new field, the list's own readers broke the tie.
- **Out, both checkers agreeing; not coded and not replaced, as in the naturalists' batch:** *Oliyampukal* (tt0230588, a protest), *Twin Peaks* 2.17 (tt0734842, a fundraising protest: nobody uses
  what is said of the pine weasel), *Gagarine* (tt12444424, the greenhouse is a mention), *Paddington* (tt15279138, one lure). **For the curator:** on 28 December they kept *Twin Peaks* 2.17 "in when the
  readers accept it"; these readers did not.
- **Wrong work:** tt7778372 (*Miles from Tomorrowland*): the dialogue read for the list belongs to another episode. Replaced by the next of the draw, *Keeping the Bees* (tt12285116), coded in `run_q`.
- The new field is only a mention or absent, but the work is in scope by another field and is coded: *Drzewa*, *Little Bigfoot*, *Biotheraphy*, *Grow Your Own*, *The Prince's Voyage*.
- **For the curator:** *Nairobi Affair*, poachers hunted down as police work: the thinnest of those kept.

## Rules the readers found unclear (not changed)
- Armed guards against poachers: protection of a species, or police work?
- Raising one animal (in) against taming and training it (out): falconry learnt from a book.
- Dams for electricity; foraging; how much knowledge is enough in "with knowledge of it".
- A pack of giant animals: a pest (in) or a monster (out)?

## Result (29 December 2026)
- 95 works of `run_p` and *Keeping the Bees* (`run_q`) coded and settled into `runs/shared/codings/`; no failed agents, no derivation errors, rules unchanged from start to end. About 48 million tokens
  (46.8 in `run_p`, 1.4 in `run_q`), cache reads apart.
- Six works had a coding (tt0061334, tt0083001, tt0119567, tt0302739, tt15006372, tt4881806). The new one replaces it and the old stays in git. Every portrayal by field is the same as before; one
  outcome changed (tt4881806, `nature_study`, positive to neutral).
- `nature_practice` is portrayed in 91 of the 96: 55 positive, 19 mixed, 13 negative, 4 neutral. In the other 5 it is a mention or absent.
- 30 of the 91 have no warning of this field. The shared sentences most used: what is released, grown or disturbed gets out of hand (14 works); the land poisoned or exhausted (12); land or water kept
  from others (3).

## Rules the coders found unclear (not changed)
- **Force against poachers**, where no knowledge of nature is named (*Mountain Patrol*, *Nairobi Affair*, *I Dreamed of Africa*, *Endangered Species*, *Gentle Ben*): raised by many coders. Section 2.1 asks
  for knowledge that can be named, and also lists protecting a species.
- **Taming and training** (out) against raising one animal with knowledge of it (in): *My Side of the Mountain*, *Rascal*, *Silver Wolf*.
- **Consent for an animal** when one act is both `veterinary` and `nature_practice`: two rules that contradict each other (*Africa: Texas Style*, *Silver Wolf*, *And Then Come the Nightjars*).
- **`practice_kind` on a `reveal`**: the validator asks for it and the sheet does not say so.
- **Killing monsters** against controlling a pest (*Reign of Fire*, *Tremors 3*); **a dam for electricity** (*Tarzan Goes to India*).
- **Kinds missing**: control of a disease of plants or herds; one plant tended for itself (now `farming_forestry`: the man-eating plants of the two *Little Shop of Horrors* count as farming); gathering wild food.
- **Culling and protecting are one field**: opposing a cull counts for conservation and against wildlife management.
- **Warnings with no shared sentence**: wild animals killed, caged or maimed by those who manage or protect them; people deprived by conservation; homes lost to great works.

## Decided by the curator (29 December 2026; `runs/medical/decisions.md`, 19)
- F3 and F4 added and 26 entries moved in `codings/`. **Settling `run_p` or `run_q` again undoes the move:** run `runs/nature_applied/move_nature_warnings.py` after it.
- *Twin Peaks* 2.17 stays out.
- **Coded again in `run_t` with the two new rules** (the curator, 29 December; two of the nine fell out, see its `doubts.md`). Poachers: tt0386651, tt0087775, tt0167203, tt0302531, tt0301339. One plant: tt0054033, tt0091419, tt0201517, tt27576658.
