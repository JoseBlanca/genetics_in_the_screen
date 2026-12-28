# Feedback, facts-b20-c1 (tt0318913, Teenage Mutant Ninja Turtles)

## (a) Rules that were unclear
1. **Settled fields and settled units disagree.** The prompt gives fields for "Origin by the Utrom mutagen", "Head of State" and "Leonardo poisoned", but the first two are not in the list of settled units. I coded the origin as backstory in "Bishop's super soldiers" and Head of State inside "Clone bodies" (whose unit lists tt1117469).
2. **Undoing a mutation: `modify` or `care`?** By A2 (an existing genome changes) a cure that turns a mutant back is `modify`, so genetic; by the row on biological agents an unexplained serum or a vaccine against a made germ is ordinary medicine. Cases: "Donatello injects the serum; she becomes human" (S2E13); "Planes spray the city and the mutants change back" (S4E25); sunlight on the Kanabo drones (S6E11, S6E25). I used `modify`, genetic and medical, technique `not_stated`.
3. **`practice_status` with "no human agent".** The validator asks for `not_applicable` when no agent has kind `human`. Here the doctors and researchers are turtles, a crocodile and aliens who are persons, so the status of Donatello's serum or Leatherhead's analysis is lost. "No agent who is a person" would keep it.
4. **Moving a mind to a clone body** (S4E17, S4E19). §5.4 makes a `care` genetic only by a biological agent. I coded `care` with technique `cloning`, plus a separate `create` for the body.
5. **An accidental mutation by somebody's substance** (the Utroms and the Turtles, Hun drenched in mutagen). Unclear whether it is an intentional act with an unforeseen outcome or `nonvolitional`; I used `nonvolitional`.
6. **Order across units.** G6 asks for story order, and §2.2 says that `order` runs on across units. I took this to mean that actions of interleaved arcs are interleaved.

## (b) Values missing from the lists
- `motive`: loneliness (the Entity: "the guy wasn't evil, just lonely"); `not_stated` used.
- `purpose`: to deceive or stage something (the false invasion); `spectacle` and `acquire` used.
- `technique_care`: transfer of a mind; `transplant` used.
No `proposals` entry was written for these: the closest values serve.

## (c) Where the sheet did not decide, ranked
1. Undoing a mutation (a2): it decides the field of eight actions in three arcs.
2. The act and field of the transfer into a clone body (a4).
3. The origin of a person who lives in a cloned body (Bishop, Stockman): `natural` with the body as a separate participant.
4. A germ that is an unintended by-product (the outbreak strain): no `create` of its own, `origin: engineered`.
5. `defends_nature`: the eggs of a people who think (S4E3) are saved after the water is measured; `no` chosen.
6. An offer accepted at the very end but not carried out (Stockman's new body): coded as `care`, `unresolved`.

## (d) Units too thin to code
None was left out. The thinnest are "Shredder clones" (makers and purpose not stated) and "Turtles Forever" (no dialogue file; the making of the soldiers is one sentence). tt0719109, tt0719110, tt0719075 and tt1019789 have no episode dossier; what is known of them comes from the other files.

## (e) Minutes
tt0318913: about 9 minutes.
