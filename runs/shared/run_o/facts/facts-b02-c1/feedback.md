# Feedback, facts-b02-c1

## (a) Rules that were unclear
- **A natural germ only held in a laboratory** (tt0612018: "spilled a sample of this flu on his hands"). §5.4 makes a natural germ genetic when it is developed, held or deployed *as a weapon*; "laboratory-made or weaponised germs" in §2.1 says the same. This sample is neither, but the settled fields make `genetic` central. I followed the settled fields.
- **An accidental release inside an intentional visit** (tt0612018, same passage). §5.2 "an accident" puts the outcome on the intentional act, but does not say whether that act is named by its aim (`discover`) or by the change (`free`).
- **`practice_status` of such an accident.** The sheet limits the slot to acts that carry out a practice; the validator asks for a value on every act of a field. I wrote `not_stated`.
- **`practice_status` when the agent is `not_stated`.** The validator warns that the act has no human agent; §5.5 says that an unnamed person is a human agent. I kept the values (five warnings).
- **The last pair of a species** (tt1436562: "to mate with the last known female to save the species"). §2.1 says `nature_practice` only; the settled fields and the dossier call it a genetic breeding plan (`mention`). No action of the work carries `genetic`.
- **Consent of animals that are persons** (tt1436562: "Shuts Blu in with Jewel over his protests"). §5.6 gives `not_applicable` to every animal in the nature fields, so the refusal shows only in `defies`.
- **A pest set on crops** (tt8411144: "breeds, starves and releases locusts to destroy crops"). `free` (a released organism), `use` (spreading a product) and `damage` (intended harm) all fit.
- **Destroying the insects and ending the project in one act** (tt8411144: "Kathir destroys the train carrying them"). I coded a `damage` and a `halt`; it is not clear when a project counts as ended.
- **`backstory` in a film told as one long look back** (tt8411144: "The film opens with Kathiravan (Kathir) blowing up a moving goods train").

## (b) Values needed and not in the lists
- `practice_kind`: a pest used as a weapon (tt8411144; proposal `pest_as_weapon`). I used `species_introduction`.

## (c) Where the sheet did not decide, most important first
1. The field of a natural germ held in a laboratory, not as a weapon.
2. The act for a pest set on crops: `free`, `use` or `damage`.
3. How far to follow a theft or chase that starts from an act of a field: S1 (c) stops after one step, S9 asks for the ends of the central participants (tt1436562, actions 7 to 17).
4. Whether blowing up a train of locusts is `nature_practice` or an act by ordinary means.
5. `defends_nature` when a farmer defends farmland for its people, helped by an entomologist's finding (tt8411144).

## (d) Units too thin to code
None: no work in units.

## (e) Minutes per work (by the clock)
- tt0612018: 3 (with the reading of the sheets)
- tt1436562: 2
- tt8411144: 2
