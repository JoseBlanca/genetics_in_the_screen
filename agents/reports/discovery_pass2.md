# Discovery pass 2: report (condensed)

142 entries added through add_entry.py (196 → 338). All IMDb IDs verified via Wikidata P345;
episode numbers from Wikidata qualifiers; FilmAffinity only where Wikidata P480 exists.
Full list of additions: `git show --stat` of the commit that added them.

## Fields to double-check
- title.es falls back to the original title unless the Spanish release title was certain. Worth checking:
  Le Déjeuner sur l'herbe, Man's Best Friend, Universal Soldier: Day of Reckoning, Nichts als die Wahrheit.
- Romanized original titles: Cherez terni k zvyozdam, Shen wei san meng long, Dyueol, Myūtsū no Gyakushū Evolution, 7aum Arivu.
- Years: The Gardener of God (2010 in Wikidata, 2011 release per Wikipedia); Orphan Black: Echoes (2024 used, Wikidata 2023).
- The Island of Dr. Moreau (1977) added although Rodríguez & Baños (2015) say this version shows no molecular-genetics influence.

## Borderline, not added
- Genetics secondary: Us (2019), Avatar, Universal Soldier: Regeneration, Austin Powers 2 (Mini-Me gag),
  4 (2004), Superman: Doomsday, Batman: Bad Blood, Vice (2015), The Greatest of All Time (2024), Jung_E.
- Weak sequels: Resident Evil: Afterlife, Mimic 3, Carnosaur 3, Sharktopus vs. Whalewolf.
- Mutants without genetic framing: X2, X-Men: Apocalypse, Dark Phoenix, The New Mutants.
- Unconfirmed: The Hunger Games: The Ballad of Songbirds & Snakes (Dr. Gaul as geneticist), The Bourne Legacy (viral, never "genetic"),
  Watchers (1988), Watchers Reborn (ID not verified), Humanoids from the Deep (growth hormone).
- Pre-genetic framing: Island of Lost Souls (1932), The Fly (1958).
- Peripheral: Sick: The Life and Death of Bob Flanagan, Interstellar, The Last Mimzy, Man's Genesis (1912).
- ID doubts: That Forward Center Died at Dawn, Breeder, The Very Idea; Orphan Black: 7 Genes (year).
- Weak or unconfirmed: Hell's Highway, Blood of the Beast, Yor, Futureworld, Godzilla vs. SpaceGodzilla, Halloween 6,
  Dawn of the Planet of the Apes, Gumby: The Movie, The Proud Family Movie.
- Episodes: Doctor Who "The Rebel Flesh"/"The Almost People"/"The Invisible Enemy", Family Guy, Rick and Morty
  "Star Mort Rickturn of the Jerri"; no IMDb ID in Wikidata: Doctor Who "Genesis of the Daleks" (strong), TNG "Genesis";
  peripheral: Outer Limits "Resurrection"/"Patient Zero", Fringe "The Same Old Story"/"Snakehead", SNW "Tomorrow and Tomorrow and Tomorrow", Picard S2.
- Series: The Venture Bros., Dark Matter, Alex Rider, Eleventh Hour, Sanctuary, Mobile Suit Gundam 00, Forensic Files.

## Sources searched
- Wikidata SPARQL: works with IMDb ID whose P921 is one of ~45 genetics subjects; fictional characters with occupation geneticist (Q3126128).
- en.wikipedia categories: Films about cloning / genetic engineering / eugenics / mutants; Television episodes about cloning / genetic engineering / eugenics;
  Television series about cloning / genetic engineering; Works about genetics; Works about eugenics; Fiction about genetic engineering / eugenics; Fictional geneticists.
- es.wikipedia: Películas sobre clonación (other Spanish categories not found).
- Fan wikis (MediaWiki API): Memory Alpha, X-Files wiki, TARDIS wiki (clone, genetic engineering, DNA, eugenics pages).
- Episode guides: Outer Limits (1995) all seasons; Fringe S1–S2 (S2 partly).
- Academic: Rodríguez & Baños, Rev Med Cine 2015 (chimeras); PMC9236223 (genetics in 238 films and 537 TV episodes).

## Not yet covered (start here next time)
TV Tropes (blocks bots; manual), Abril Gallego thesis "Genética y cine", Domaradzki 2023 (145 films), Kirby's Lab Coats in Hollywood,
Letterboxd lists, Stargate and Black Mirror guides, Doctor Who classic serials, Fringe S3+, Spanish teaching blogs.
