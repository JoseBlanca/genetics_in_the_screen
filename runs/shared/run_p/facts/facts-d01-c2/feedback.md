# Feedback, facts-d01-c2

Works: tt0055793 Big Red, tt0101628 Critters 4, tt0112908 Drzewa, tt0116329 Fly Away Home, tt0117909 Earth.

## (a) Rules that were unclear

- **S1, the link before a protected ending** (Big Red: "Red, then Rene with the rifle, save him; the lion is shot"). S1 (d) admits the act that ends a central participant's story, but not the act that causes it when that act is off the thread. I kept the rescue so that `caused_by` has no gap.
- **S1 with a field that is only a mention** (Big Red, breeding; Earth, "He's been in an asylum"). The mention's own acts stay out even when the last scene answers them (Haggin takes back "irresponsible") or when they frame who the protagonist is.
- **Testing a made creature** (Critters 4: "tests them, forces their maturity with a 'metabolic accelerator'"). The closed list of genetic actions in §5.4 has no `use` that tests a genetic product. I coded `genetic`, technique `none`.
- **`experimental` for plants** (Drzewa: "runs experiments on plants in her home laboratory"). The sheet ties it to `animal_experiment` in `nature_study` and does not mention `plant_experiment`.
- **Agency of an animal or alien that also plans** (Critters 4: the Krites kill, but also set the ship's course and work laboratory equipment). S1 (f) says `instinctive`; the key for agency would say `intentional` for some acts, which sits badly with `mind: sentient`.
- **Harm by a studied plant** (Drzewa: "A tree kills Mr Morawski while he is cutting its roots"). S1 (f) gives `instinctive`, while whether plants have a will is the question the film asks.
- **Consent for an animal cared for against its owner's order** (Big Red: "Haggin orders him put to sleep. Rene takes the dog"). The sheet covers an owner who agrees, not one who objects. I coded `no_one`.
- **A strike that stops a practice** (Earth: "accuses the labourers, and they stop work"). Is it an act of the field (it ends the practice) or a labour dispute with field `none`?
- **Trying to get hold of a being without holding it yet** (Critters 4: Tetra "offers three times the salvage rate"). I used `use`, purpose `acquire`.
- **`time`** when the dossier gives no period (Big Red, Drzewa, Earth): `not_stated` by G4, although `contemporary` is probable. Coders may differ here.

## (b) Values needed that the lists did not have

- `claim`: a value for claims about what animals, plants or nature are, feel or are worth (Drzewa; proposal `nature` in the file).
- `profession`: an animal control officer (Fly Away Home, Seifert). I used `ranger_warden`; no proposal entered, only a doubt.

## (c) Where the sheet did not decide, ranked

1. How far S1 reaches when the field that drives the story is a small part of it (Earth, Big Red): most of the plot falls outside.
2. `unheard_of` or `new` for a practice that people have heard of as an idea but thought impossible (Fly Away Home).
3. Training and journey as one `care` or two (Fly Away Home): "one action for each kind of work" against S3 and the events in between.
4. `coding_basis` when the main event is resolved but the fates of the characters are not told (Drzewa: `thin`).
5. `regime` when an act breaks rules but is public and applauded (Fly Away Home: `clandestine`).
6. `halt`, `conceal` or `reveal` for a scientist who declares her own discovery a lie, the dossier not saying which is true (Drzewa).
7. Defending a place: `care` or `halt` (Fly Away Home).

## (d) Units too thin to code

None: the five works are films, coded whole.

## (e) Minutes per work (from the clock, reading included)

| Work | Minutes |
|---|---|
| tt0055793 Big Red | 1.5 |
| tt0101628 Critters 4 | 2 (one more error fixed during the next work) |
| tt0112908 Drzewa | 2 |
| tt0116329 Fly Away Home | 2 (two errors fixed during the next work) |
| tt0117909 Earth | 1.5 |
