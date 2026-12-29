You are coder being-b1-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/being.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt1587807 · Mega Piranha (2010, film): `works/dossiers/tt1587807.md`, `works/dossiers/tt1587807.enrichment.md`
  - being `PI`: the piranhas of lot L-23. Made or changed: increase the local food supply by genetically redesigning certain species of fish to make them more robust
- tt0096804 · American Ninja 3: Blood Hunt (1989, film): `works/dossiers/tt0096804.md`, `works/dossiers/tt0096804.enrichment.md`
  - being `NI`: the ninja clones. Made or changed: The English source states that Dr. Saxon leads an "army of genetically-engineered ninja clones"
- tt0260136 · The Avenging Fist (2001, film): `works/dossiers/tt0260136.md`, `works/dossiers/tt0260136.enrichment.md`
  - being `BE`: Belle. Made or changed: So they picked your father's spermatozoon for genetic transformation.
  - being `NO`: Nova. Made or changed: So they picked your father's spermatozoon for genetic transformation.
- tt5957644 · Medusa (2016, episode): `works/dossiers/tt5957644.md`, `works/dossiers/tt5957644.enrichment.md`
  - being `JO`: J'onn J'onzz. Made or changed: the infusion of M'gann's blood that saved him "also poisoned me" and he is turning into a White Martian
- tt1234462 · The Pilot Episode Sanction (2008, episode): `works/dossiers/tt1234462.md`, `works/dossiers/tt1234462.enrichment.md`
  - being `SP`: Spanky, the "big boss" ape. Made or changed: These western lowland gorillas are genetically engineered.
  - being `AP`: the Simionics gorillas. Made or changed: These western lowland gorillas are genetically engineered.
- tt15360764 · Mutation on Mars (2021, film): `works/dossiers/tt15360764.md`, `works/dossiers/tt15360764.enrichment.md`
  - being `CH`: the lizard-chameleon creature. Made or changed: The opening shows that the hybridisation of a Parson's chameleon and a bearded lizard is part of the base's research
  - being `WH`: the flying whale creature. Made or changed: he worked on a baleen whale embryo, whose growth rate became enormous when combined with the microorganisms, and injected a "genetic mutant fluid" into a lizard–chameleon hybrid to make it tougher
- tt5884052 · Pokémon: Detective Pikachu (2019, film): `works/dossiers/tt5884052.md`, `works/dossiers/tt5884052.enrichment.md`
  - being `MW`: Mewtwo. Made or changed: A man-made abomination created in a laboratory using DNA from the fossil remains of the Ancient Mew.
  - being `PK`: Pikachu. Made or changed: Mewtwo healed Harry’s wounded body, and Pikachu volunteered to have his consciousness fused with Harry’s to continue the investigation, which erased both their memories [wikipedia_en].
  - being `DI`: the Ditto posing as Roger and Ms. Norman. Made or changed: the film labels them "Power enhancement" and "Growth enhancement" tests of Pokémon evolution [dialogue]; [enrich_2] calls the Greninja "genetically modified".
- tt8589698 · Teenage Mutant Ninja Turtles: Mutant Mayhem (2023, film): `works/dossiers/tt8589698.md`, `works/dossiers/tt8589698.enrichment.md`
  - being `TU`: the Turtles (Leonardo, Raphael, Donatello, Michelangelo). Made or changed: the mutagen falls into the sewers of New York City [wikipedia_en]. The ooze transforms four turtle brothers—Leonardo, Raphael, Donatello, and Michelangelo—and a rat named Splinter into humanoid mutants
  - being `SF`: Superfly. Made or changed: Stockman has created a mutagenic ooze intended to form his own mutant animal family, starting with a housefly
  - being `GA`: Superfly's mutant gang (Bebop, Rocksteady, Wingnut, Leatherhead, Genghis Frog, Mondo Gecko, Ray Fillet, Scumbug). Made or changed: Stockman has created a mutagenic ooze intended to form his own mutant animal family, starting with a housefly
- tt0102709 · Primal Rage (1988, film): `works/dossiers/tt0102709.md`, `works/dossiers/tt0102709.enrichment.md`
  - being `BA`: the laboratory baboon. Made or changed: It's not a disease. The monkey had an abnormal reaction to synthetic protein that I'm developing.
  - being `DB`: Debbie. Made or changed: Debbie is bitten by Duffy, changes, and attacks people at the Halloween party
  - being `DU`: Frank Duffy. Made or changed: Inside the laboratory, Duffy is bitten by a rabid monkey
- tt0109791 · Felidae (1994, film): `works/dossiers/tt0109791.md`, `works/dossiers/tt0109791.enrichment.md`
  - being `BR`: the new breed. Made or changed: Over years, Claudandus created a new breed of cat with ancient traits, aiming to recreate the primal ancestor of all domestic cats, capable of wiping out humanity

**Write**, in `runs/being_pilot/main/coders/being-b1-c1/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/being-b1-c1` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/being-b1-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
