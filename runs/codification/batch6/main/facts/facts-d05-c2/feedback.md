# Feedback of facts-d05-c2: tt0123816, Earth: Final Conflict

## (a) Rules that were unclear

- **Order in a work in units.** G6 asks for story-world order and §2 says that `order` runs on across units. The 17 storylines interleave (tt0568719 serves two). I grouped the actions by unit, in story order inside each.
- **Experiment and change (§5.2, two actions).** It is clear when the aim is to know (Joyce's self-test, "Joyce has already injected herself"), less so when the aim is to make something and the story still says "experiment" (Moonscape: "bioengineer human volunteers into warriors"; the Hartley twins: "the first attempt to create a Taelon–human hybrid"). There I coded one `modify`, `experimental: yes`.
- **Gene therapy: `modify` or `care`.** The key (A2) gives `modify`; the declined gene therapy of §5.2 is `care` {engineering}. Curzon's "new form of gene repair" is coded `modify`.
- **Technique of a `reveal` or `conceal` of a genetic fact.** The sheet gives none. I used `none` throughout.
- **Consent of someone who declines.** When the patient is the decliner (Hubble, Renee, Liam and the stasis tank) I wrote `agreed`; the key asks about the act, which did not happen.
- **Consent of the dead or of a copy.** Rayna's image "begs him to destroy the probe and end her pain", and Sahjit remakes her.
- **A participant who dies twice.** Zo'or is destroyed in "Point of No Return" and revived in "Boone's Assassin". One `story_end` per unit handles it.

## (b) Values needed that the lists do not have

- `affiliation`: a clandestine resistance movement (Boone, Lili, Liam, Renee, Augur, Street). Coded `community`; proposal in the file.
- `act`: two existing beings fused into one (the joinings). Coded `modify`; proposal in the file.
- `affiliation` for an alien state: the Taelon Synod is coded `civil_government`, the Atavus `military`.

## (c) Where the sheet did not decide, most important first

1. **How far to split the making of hybrids** in "The Atavus-human hybrids". One action for the unnamed hybrids; own actions for Melissa, Zack, Jeremiah, Street, Zo'or and Michaels.
2. **Whether a "joining" told as energy is genetic** ("The Summit", "Point of No Return", "Boone's Assassin"). Coded genetic, technique `unexplained` (with `evolution` where species return to their ancestor), because descent is the ground given.
3. **Copies that the dialogue says are not clones** (Rayna; the Pad'ar bodies with "an identical DNA sequence"). Coded `cloning` with a doubt.
4. **Alteration by transfusion** (Lili): only the series article speaks of DNA.
5. **Unnamed agents of a death** (Walkin, Stephen, Jeremiah): sources infer or leave open.

## (d) Units of series too thin to code

None was too thin. The weakest genetically:

- **Ep 2.13 "Second Chances"**: genes appear in two second-hand descriptions; the plot turns on planted memories.
- **Ep 1.7 "Resurrection"**: the experiments are never shown or described.
- **The joining of Taelons and Jaridians**: told as energy and descent.

Inside the hybrid arc, "Death Suite", "Art of War" and "Deportation" show no genetic act of their own.

Genetic episodes in the enrichment's table but not in the settled split, so not coded: tt0568674 (poison matched to a telepath's DNA), tt0568686 (the probe copies Augur) and tt0568645 (DNA identification, own entry).

## (e) Minutes per work

- tt0123816: about 15 minutes.

## Notes

- 208 actions: 5 to 15 per unit, 44 in the season-long hybrid arc (15 episodes). Over target: "Between Heaven and Hell" (15), "A Little Bit of Heaven" (11), "First Breath" (12) and the hybrid arc (44).
- The validator's two remaining warnings are left as they are: Arial's illness and Jeff Peak's death are shown as suffered.
- The script in `scratch/` checked every evidence quote against the dossiers; all were found.
