# Feedback, facts-d04-c2

## (a) Rules that were unclear

- **Consent when the agent is a pathogen** (§5.6). Stripperland, "A virus turns women into flesh-eating strippers"; The Last Chance, Reinold's turning. The body is changed by an act of a field, so consent seems to apply, but nobody could have asked for it. I wrote `not_applicable`.
- **Consent of the prevented** (§5.6). The Last Chance, "I will not risk having children that could turn out to be a freak like me!". `proxy` (a parent acting for the child's benefit) or `no_one`? I wrote `proxy`.
- **Vaccinating the public with a barely tested vaccine** (§2.1). The Last Chance, "Thousands of people lined up for vaccinations". Giving it is `medical`, trying it is `medical_research`; I coded both, with `genetic`.
- **A non-biological remedy said to act on genes** (§5.4). The Last Chance, the crystal destroys the virus "at a genetic level". The biological agent row covers viruses, vaccines and cells, not a mineral. I coded it genetic, `unexplained`.
- **`practice_status` of a misuse** (§5.5). Eye for an Eye, the heroin injections. "Judge the technique, not its misuse" gives `established` for a secret poisoning, which may mislead a reader of the table.
- **`regime` when the practice is ordinary and its use secret** (§7). Eye for an Eye: `normalised` (care home, hospital) or `clandestine` (the poisoning the story turns on).
- **`decided_by` for ideas not about heredity** (§4.2). The Glass Boy: the values were written for heredity; I used `will`.
- **`complete` or `thin`** (§8). The Glass Boy: the conflict (will he accept?) is settled, the operation's result is not shown.
- **An examination of body and mind in one visit** (§2.1). The New Hands, Pretorius: one `discover` with `medical` and `mind_not_stated`; the validator warns, and I left it.

## (b) Values needed that the lists did not have

- A relation for a grandparent (The New Hands, May and Bram): entry in `proposals`.
- An act for leaving or denying an inheritance (Eye for an Eye, Padín's will): `reject` used, see the doubt.
- An act for making a body part that is not a being (The New Hands, the sewn hands): merged into the transplant.

## (c) Where the sheet did not decide, ranked

1. Eye for an Eye: Padín's will (`reject`, `damage` or `care`); it is the turn of the ending and its purpose is not stated.
2. The Last Chance: whether the crystal is genetic, and whether a thing can be the agent of a change.
3. Eye for an Eye: Julia's death, coded with agent `not_stated` and no cause, because the dossier gives none.
4. The New Hands: Maitland's transplant, `new` (his book claims the method) or `unheard_of` ("a scientific breakthrough"); and whether the hands' love of cutting is an outcome of it, since Bram killed before.
5. Stripperland: the origin of the virus, `contested`; the rumoured military experiments are not coded as an action.
6. The Last Chance: Reinold's `story_end`, `transformation` rather than an unstated death.

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

From the clock at each validator run; reading and coding of consecutive works overlapped, so they are approximate.

| Work | Minutes |
|---|---|
| tt1710900 Stripperland | 1.5 |
| tt3570210 The Last Chance | 1.5 |
| tt5389980 The Glass Boy | 1 |
| tt7967412 Eye for an Eye | 1 |
| tt7995346 The New Hands | 1.5 |

## Notes on the files

- The New Hands: the `order` numbers skip 16; no action is missing.
- Works 2 to 5 were written by the scripts in `scratch/` (`build.py`, `w_*.py`); `scratch/check_quotes.py` found every quote in the dossier or the enrichment, citation tags and quotation marks aside.
- Each dossier and enrichment was read before its `central_conflict` was written, and each sentence was written before its work was coded.
