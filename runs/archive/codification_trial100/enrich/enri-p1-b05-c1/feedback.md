# Feedback: enri-p1-b05-c1 (Clone High, tt0305011)

## What was done

- Series file `works/dossiers/tt0305011.enrichment.md`.
- 8 episode dossiers in `works/dossiers/episodes/`: tt0542906 (1.1), tt0542905 (1.2), tt0542903 (1.3), tt0542907 (1.4), tt0542908 (1.6), tt0542902 (1.9), tt0542910 (1.12), tt0542904 (1.13).
- Pages fetched (all through webget): the fan-wiki page of all 13 episodes (`works/sources/<episode_id>/enrich_1.txt`); series `enrich_1` (Wikipedia, the episode list redirect), `enrich_2` (fan wiki, Scudworth), `enrich_3` (fan wiki, Secret Board), `enrich_4` (fan wiki, Mr. Sheepman).
- Dialogue: all 13 episodes extracted from the OPUS corpus with `subtitle_corpus.py get`; all 13 match (verdicts with deciding names in the series file).

## What in the brief was unclear or did not fit

- **A series whose premise is genetic.** Every episode of Clone High opens with the theme song about the clones' making and is set among clones, so "every episode with a genetic story" could mean all 13. I gave a dossier to episodes whose plot turns on the clones as made things (the Board's and Scudworth's plans for them, a clone measured against its original, engineered beings) and listed the rest as "premise only". The brief could say how to treat a series in which the genetic premise is in every episode.
- **Revival under the same title.** The existing dossier (built from Wikipedia) mixes in the 2023–2024 revival, which Wikipedia gives a separate IMDb entry; `enrich_context.py` lists only the 13 season-1 episodes for tt0305011. I treated the revival as out of scope and recorded it under Corrections. If the revival is in the database (or should be), it needs its own enrichment.
- **Labels for another episode's dialogue in an episode dossier.** The brief gives `[series enrich_5]` and `[dialogue: <episode_id>]` for the series file, but not how an episode dossier cites a different episode's dialogue. I wrote "(dialogue of tt0542908)" once, in an Uncertainties line.
- Speaker labels: the OPUS texts here have few; many attributions rest on the fan wiki's plot or the scene. Lines I could not attribute are marked "unlabelled".

## Thin sources

None were thin: the fan wiki has a long plot page for every episode, and the dialogue was available for all 13. Wikipedia itself is thin on the clone plot.

## Minutes

About 45 minutes for the series (13 dialogue files, 17 pages, 8 episode dossiers).

## Questions for the curator

I wrote no dossier for these five episodes. Should any of them have one?

- **tt0542913, 1.5 "Sleep of Faith: La Rue D'Awakening"**: Abe goes without sleep for Cleo before the PXJT exams; Gandhi learns for the test from a trucker. The Board's subplot is a separate conspiracy: the exams feed pencil lead to Scangrade, a world-domination robot, which Mr. Butlertron defeats. Nothing about the clones' making.
- **tt0542911, 1.7 "Plane Crazy: Gate Expectations"**: Cleo goes to a dance show in Canada and Abe chases her; Gandhi becomes a rap star. Scudworth plans to "implant these brain-wave transmitters into the clones' brains" to watch them ("you know how I like to perform evil surgery"), but a skunk foils him all episode. Experimentation on the clones, but not genetic.
- **tt0542912, 1.8 "Raisin the Stakes: A Rock Opera in Three Acts"**: a musical about smoking raisins. In Gandhi's drug dream he is told his quiet strength will lead them "like your clonefather, the original Gandhi", and a song has "You were my cloned conception... For you are my son"; he defeats a dragon "taking inspiration from his clonefather" (fan wiki). A passing use of the clonefather theme.
- **tt0542909, 1.10 "Litter Kills: Litterally"**: the narrator promises "a clone dies tonight"; JFK's friend Ponce de León dies and JFK grieves; Gandhi lands on death row. Ponce says "there's no fountain of youth" (a nod to his original). Cloning only as setting.
- **tt0542914, 1.11 "Snowflake Day"**: a holiday episode; no genetic content beyond the theme song.
