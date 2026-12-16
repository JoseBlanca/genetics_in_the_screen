# Work sets: proposal (franchise and source)

## Method

1. `scratch/wd_fetch.py`: every entry of `data/titles/` (740, all types) looked up on Wikidata by IMDb id
   (P345) through `api` of `scripts/fetch_posters.py` (so through `scripts/webget.py`); 736 found
   (not found: Gav-n tt1805236, Unloved tt1376282, The Henderson Monster tt0080859, Corporate Prey
   tt7638994). Read P8345 media franchise, P179 part of the series, P144 based on, P155/P156
   follows/followed by, P4969 derivative work, P1877 after a work by, P361 part of; the items they
   point to were fetched two more levels up, so an episode reaches its series and the series its franchise.
   Saved in `scratch/wd.json`.
2. `scratch/wd_groups.py` → `scratch/wd_groups.txt`: entries grouped by every shared ancestor
   (franchise side) and by shared "based on" target, with remakes chased one step (source side).
3. `scratch/dossier_rel.py` → `scratch/dossier_rel.txt`: sentences from the dossiers with sequel,
   prequel, remake, spin-off, based on, adaptation, franchise. Used to confirm and to add links missing
   on Wikidata (Triassic World, The Invisible Boy, Unloved/Born Bad, Frankenstein).
4. Judgement on the candidates, then `scratch/build.py` writes the two CSVs from a curated list.
   Series sets are generated from `episode.series_imdb_id` (series with at least two entries; the
   series entry itself is added when it exists).

Rules applied (curator's rulings):
- **A franchise set is one continuity**, not one brand. A reboot, a remake or a separately produced
  continuity starts a new set; a continuity with only one work in the database is not a set. Remakes
  and retellings are linked to their original through `source` sets instead.
- **A franchise set links separate works**: no franchise set only groups episodes of one series (the
  series set does that). Franchise sets may contain episodes when they join works across series or
  with films (Star Trek Prime, Doctor Who, Stargate, X-Files, Futurama, DCAU, Law & Order US, Buffyverse).

Rejected Wikidata groupings: shared author through P1877 (Crichton, Philip K. Dick, James Patterson),
"National Film Registry", MCU phases and sagas, "Multiverse". Same title but unrelated works were not
grouped: Switched at Birth (1991 and 2011), Ultraviolet (1998 series and 2006 film), The Escape (1914
and 2016), the three films called DNA.

"Published" = scope groups non-empty, `site_exclusion` `not_applicable`, not a documentary.

## Counts

| kind | sets | works | published works |
|---|---|---|---|
| franchise | 47 | 209 | 203 |
| source | 22 | 50 | 47 |
| series | 22 | 119 | 114 |
| franchise or source | 69 | 250 | 241 |
| any kind | 91 | 293 | 282 |

Sets with fewer than two published members (present in the database, idle in a published-only
analysis): `ws_buffyverse` (Angel episode unpublished), `ws_invisible_boy` (first film unpublished),
`ws_src_andromeda_strain` (both unpublished), `ws_src_utopia` (US remake unpublished).

## Changes after the curator's rulings

Brand sets split into continuities (continuities with one work in the database dropped):
- Star Trek → `ws_star_trek_prime` (40: all Prime series episodes, Wrath of Khan, Nemesis, Picard, Section 31). Kelvin timeline: only Star Trek Into Darkness → no set.
- Resident Evil → `ws_resident_evil_anderson` (6 films 2002–2016) and `ws_resident_evil_cg` (Degeneration, Damnation, Vendetta, Infinite Darkness, Death Island). Single, no set: Welcome to Raccoon City (2021 reboot), Resident Evil (2026), the Netflix series (2022), Biohazard 4D-Executer.
- Superman → `ws_dceu` (Man of Steel, Batman v Superman). Single, no set: Superman IV (Reeve), Reign of the Supermen (DC Animated Movie Universe), Superman: Red Son (Elseworlds), Superman (2025, DCU), DC League of Super-Pets. Smallville episodes stay in their series set only.
- Batman → `ws_dcau` (On Leather Wings, Splicers, Batman Beyond: Return of the Joker); Batman v Superman is in `ws_dceu`.
- Spider-Man → `ws_amazing_spider_man` (Webb's two films); `ws_sony_spider_man_universe` kept (Venom, Morbius: Sony's own continuity); Brand New Day stays in `ws_mcu`. Single, no set: Spider-Man (2002, Raimi), Spider-Noir.
- X-Men → `ws_x_men_fox` (X-Men, The Last Stand, First Class, Days of Future Past, Logan). The Gifted and X-Men '97 dropped (each alone in its continuity).
- Planet of the Apes → `ws_planet_of_the_apes_reboot` (unchanged members: only the 2011 series is in the database; no original or Burton film).
- Godzilla → `ws_godzilla_heisei` (Biollante, King Ghidorah). Single, no set: Godzilla Against Mechagodzilla (Millennium), Godzilla vs. Kong (MonsterVerse).
- Evangelion → `ws_rebuild_of_evangelion` (3.0, 3.0+1.0); the TV series is alone in its continuity.
- Lupin III → dropped: The Mystery of Mamo (1978) and The Immortal Bloodline (LUPIN THE IIIRD continuity, 2025) are different continuities.
- Alien/Predator → `ws_alien` unchanged (prequels in the same continuity); The Predator alone.
- Doctor Who → unchanged, one continuity (the 2005 revival continues 1963).
- MCU → `ws_mcu` kept as one continuity (see doubtful cases).
- Other splits found: Lilo & Stitch → `ws_lilo_stitch` (original animated continuity, 6) and the 2025 live-action remake only in `ws_src_lilo_stitch`; Pokémon → `ws_pokemon_anime` (The First Movie, Genesect), with Mewtwo Strikes Back – Evolution only in `ws_src_mewtwo` and Detective Pikachu alone; Piranha → `ws_piranha` (1978 and Piranha II), the 1995 remake only in `ws_src_piranha`; Law & Order → `ws_law_and_order_us` (L&O, SVU), Law & Order: UK only in `ws_src_born_bad`; Star Wars → `ws_star_wars` (Disney canon), Clone Wars (2003 microseries, now Legends) dropped; James Bond → dropped (Die Another Day, Brosnan; No Time to Die, Craig reboot).
- New franchise sets for sequel pairs that are one continuity inside a source set: `ws_dune_villeneuve` (Dune 2021, Part Two), `ws_guyver_films` (The Guyver, Dark Hero).
- Dropped as one-series groupings: the two Outer Limits pairs, USS Callister, Red Dwarf's Polymorph.

## Doubtful cases

- `ws_mcu` + Agents of S.H.I.E.L.D. and Inhumans: Marvel Television (ABC) series, officially MCU but their canon status is disputed; split them off if production team matters.
- `ws_mcu` + The Fantastic Four: First Steps: set on another Earth of the MCU multiverse; kept in the MCU.
- `ws_x_men_fox`: First Class is a soft reboot and Days of Future Past rewrites the timeline, but the films are linked by characters and plot; Logan's place in the timeline is unclear.
- `ws_resident_evil_cg` + Infinite Darkness: series in the same game canon as the CG films; the Netflix series (2022) claimed the game canon too but contradicts it, left alone.
- `ws_species` + Species: The Awakening: standalone sequel with no story link to the other three.
- `ws_deep_blue_sea`: Deep Blue Sea 2 is a "stand-alone sequel"; 3 follows 2; continuity with the 1999 film is thin.
- `ws_dragon_ball`: Bio-Broly is a non-canon Z film, Super Hero is canon Super; same characters, continuity unclear.
- `ws_lilo_stitch` + Stitch! (Japanese anime): Spanish Wikipedia says it is not canon to the American continuity.
- `ws_blade_runner` + Soldier: the writer's "sidequel" claim was later retracted; "unofficial sequel".
- `ws_universal_soldier`: Day of Reckoning follows Regeneration, which ignores the earlier sequels; same continuity as the 1992 film.
- `ws_pokemon_anime`: the films of the anime are loosely continuous with the TV series; Genesect is a Best Wishes-era film.
- `ws_buffyverse`: one published Buffy episode, one unpublished Angel episode.
- `ws_src_frankenstein`: loose versions (Flesh for Frankenstein, Blackenstein, the 2007 gender-swapped TV film); The X-Files "The Post-Modern Prometheus" left out (homage only).
- `ws_src_hot_zone`: Outbreak (1995) has P144 The Hot Zone on Wikidata, but it was only loosely inspired by the book.
- `ws_src_mewtwo`: remake not linked on Wikidata (P144 missing); relationship well known.
- `ws_src_watchers`: Watchers II is called a sequel but retells the novel from scratch; kept as source only, no franchise set.
- Not proposed as source sets, because the original is not in the database: Quarantine (remake of REC; Quarantine + Quarantine 2 are a franchise set), Day of the Dead 2008 (remake of 1985), The Blob 1988, Spiral (Ring series), Badland Hunters (Concrete Universe).
- Space Seed (TOS) → The Wrath of Khan: in `ws_star_trek_prime`; Star Trek Into Darkness (Kelvin) retells Khan but is alone in its continuity, and no source set links it.

## Possible typing or duplication problems

- Watchmen: the series tt7049682 and its episode tt9106932 ("If You Don't Like My Story, Write Your Own") are both entries; possible double count of one story.
- Star Wars: The Clone Wars: film tt1185834 and series tt0458290 (both 2008) are separate works (the film launches the series), not a duplicate, but closely tied.
- Miniseries typed `series`: The Andromeda Strain 2008, The Stand 1994, Frank Herbert's Dune, Switched at Birth 1991, The Day of the Triffids 2009. Consistent; noted for the curator.
- Not on Wikidata by IMDb id: Gav-n, Unloved, The Henderson Monster, Corporate Prey.
