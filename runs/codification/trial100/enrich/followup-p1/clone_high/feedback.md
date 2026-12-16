# Feedback: follow-up p1, Clone High (tt0305011)

## What was written

- Five new episode dossiers in `works/dossiers/episodes/`: tt0542913 (1.5 "Sleep of Faith"), tt0542911 (1.7 "Plane Crazy"), tt0542912 (1.8 "Raisin the Stakes"), tt0542909 (1.10 "Litter Kills"), tt0542914 (1.11 "Snowflake Day"). All 13 season-1 episodes now have a dossier. The eight existing ones were not touched.
- Series file `works/dossiers/tt0305011.enrichment.md`: the two "no dossier" rows of the table now point to the new dossiers (kind "premise (genetic setting)"); a row records that there are no compilations, recaps or clip shows in season 1; the "how they were found" paragraph explains the new rule; the clonefather paragraph adds what the new episodes show (Gandhi's "clonefather" and "the real Gandhi", the original Lincoln's "cloned conception" song, Cleo as "the clone of Cleopatra", and the jokes in which clones echo their originals' fates: Kennedy, Ponce de León, Buddy Holly).
- No pages fetched: the fan-wiki page of each episode was already saved as `works/sources/<episode_id>/enrich_1.txt`; the Wikipedia episode summaries were in the series' `enrich_1`.
- Dialogue: the five OPUS texts were already in `cache/opus/texts/`; all five match (deciding names in each dossier's header). `uv run code/validate.py`: all files valid.

## Problems

- None of the five is a clip show or recap; each opens with a short "Previously on" bit, but has its own plot.
- Several lines have no speaker in the subtitles (the singer of "My Son", the PTA line about Gandhi, Scudworth's lines in ep. 5, the Scangrade defeat); marked as unlabelled with the fan wiki's attribution where it gives one.
- "Snowflake Day" has nothing genetic beyond the theme song; its dossier says so. Years follow the first broadcast (2002 for 1.5 and 1.7, 2003 for the rest).

## Minutes

About 20 minutes.
