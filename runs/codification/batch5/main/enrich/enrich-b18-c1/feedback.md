# Feedback: enrich-b18-c1 (tt0131613, Teenage Mutant Ninja Turtles, 1987)

## What was unclear or did not fit

- **Premise rule.** The premise is a mutation, but mutants are the heroes of every episode. I gave a dossier when a mutation, a mutagen, a cure, a cloning or a genetic claim drives a scene, whether or not genes are named. That makes 50 dossiers. A stricter rule (genes, DNA or cloning named) would leave far fewer.
- **Mislabelled dialogue.** Most of season 5 in the corpus is shifted by one or more episodes, and six other files are duplicates or belong to another episode. The full map is in the series file under "Dialogue check". `subtitle_corpus.py` could take such a map.
- **"Dialogue wanted"** in the series file also lists four episodes whose dialogue is missing but which show no sign of a genetic story.
- Most subtitle files have no speaker labels. Turtlepedia's transcript pages give speakers for some episodes, but the ones used cover only the first part.

## Thin sources

- "Snakes Alive!" (tt0822270): no dialogue, only wiki pages and a season article.
- "Doomquest" (tt0888398): no episode page found, but the dialogue is complete.
- Turtlepedia plots are often a few lines; the dossiers rest mainly on the dialogue.

## Method and time

- Six helper forks wrote the episode dossiers; I wrote the series file.
- A script checked all 50 for sections, synopsis length (300 to 800 words), labels that point to a saved file, and quotes present in the dialogue or a saved page. Differences left are corrected subtitle spellings and phrases quoted from another episode's page. I did not reread every dossier whole.
- I replaced a few of the helpers' own adjectives about characters; others may remain.
- Pages saved: 106 (18 for the series, 88 for episodes).
- Time: about 10 minutes in all (02:06 to 02:16) for the one title, with the forks in parallel.

## Questions for the curator

Dossiers written, but I doubt they belong:
- tt0767616 "The Catwoman from Channel Six" (2.12): a matter transporter mixes April with a cat; the dialogue names no genes or mutagen.
- tt0767565 "Enter: The Fly" (2.7): a disintegrator merges Baxter with a fly; Krang calls it a cross-mutation.
- tt0767549 "Beware the Lotus" (3.28): the genetic code of turtles is stolen to program a tracker, in two short scenes.
- tt0767594 "Raphael Meets His Match" (4.32): a pirate plot; only the flashback to Mona Lisa's origin is a mutation.
- tt0782613 "Landlord of the Flies" (5.9): Baxter's flies hold the city to ransom because Krang promises to make him human; genes and mutagen are never named.
- tt0823104 "Donatello Trashes Slash" (6.11): a ray turns people into turtles, with no explanation.
- tt0822270 "Snakes Alive!" (6.13): a scientist becomes a snake mutant through venom; no genetic term in the wiki pages.
- tt0823106 "H.A.V.O.C. in the Streets" (8.5): one scene turns a convict into "pure energy"; it is the middle of an arc.
- tt0793276 "Turtles to the Second Power" (10.5): the genetics is only in the transfusion and Carter's departure; kept as the end of the arc.

No dossier, but doubtful:
- tt0767601 "Shredderville" (3.43): the Turtles dream of a world where they were never mutated.
- tt0767596 "Return of the Fly" (3.22): Shredder wins Baxter over by promising to make him normal again.
- tt0767636 "Unidentified Flying Leonardo" (4.54): a scientist enlarges crops with a ray, called "agri-genic research".
- tt1846336 "Planet of the Turtleoids, part 2" (5.20): the mutants made in part 1 fight and are caught.
