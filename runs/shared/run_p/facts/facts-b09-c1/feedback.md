# Feedback of facts-b09-c1

## (a) Rules that were unclear
- **Killing monsters as practice** (§2.1, "study or practice of nature"): "killing one dangerous animal or a monster" is out, "controlling a pest or a plague" is in. *Reign of Fire* ("hunts down and kills the dragon that attacked the fields", by what is known of its sight) and *Tremors 3* ("ignite the creatures' gas") fall between: many monsters, killed one or a few at a time by knowledge. Coded as `nature_practice`, with doubts.
- **`halt` when a project ends by defeat or death**: *The Mumbo Jumbo* ("is defeated, crying that he will return") does not say what becomes of the business; in *Tremors 3* the study ends because its members are killed. Coded a `halt` in the first, not in the second.
- **`cost_to_animal` for remains of animals killed by the same people, but not for the study**: *Reign of Fire* ("of more than 200 dragons they have killed, all seem female"). The rule names only "remains found dead". Coded `not_applicable`.
- **Destroying a place to restore it**: *Charisma* ("to make all of it die so that the original ecosystem can return"): `damage`, or `use` (changing a place)? Coded `damage`.
- **`stance` on a `reveal` whose topic is knowledge**: it is `not_applicable`, which is the default, yet the validator asks for it to be written. The format could say so.
- **Regime of `nature_practice` when several practices of different standing meet**: *Charisma* (open planting, secret poisoning), *Tremors 3* (banned hunting, lawful protection).

## (b) Values needed that the lists did not have
- `practice_kind`: one plant tended for itself (*Charisma*: "Kiriyama props and tends the weakening tree"). `one_animal` has no counterpart; proposed `one_plant`, coded `farming_forestry`.

## (c) Where the sheet did not decide, ranked
1. Monster hunting done by knowledge of the monster (*Reign of Fire* 12, *Tremors 3* 1, 8, 14, 16, 17).
2. Killing a forest or a tree to save the ecosystem: act and `practice_kind` (*Charisma* 3, 14).
3. Whether an implied end of a project is a `halt` (*The Mumbo Jumbo* 8, *Tremors 3* 9).
4. Saving one animal when the files list the story under the field but name no knowledge used (*Askari* 17: field `none`).
5. An alleged and denied motive (*Askari* 9: Patrick's ivory deal; `not_stated`).

## (d) Units of series too thin to code
None: all five works are films.

## (e) Minutes per work
From the clock at each validation (reading the dossier included; 23:26:48 to 23:34:38):
tt0201517 1.5 · tt0245299 1 · tt0253556 2 · tt0259685 1.5 · tt0284769 1.5.

## Validator
0 errors. One warning left on purpose: *Askari* action 1 (the earlier cull of the A family), `practice_status: established` with agent `not_stated`. The cull was done by people the dossier does not name, and the sheet (§5.5) says that an unnamed person is a human agent.
