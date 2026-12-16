# enri-p1-b06-c1 feedback

Title: tt0866432 Painkiller Jane (2007), series, 22 episodes. About 45 minutes.

Written: `works/dossiers/tt0866432.enrichment.md` and 9 episode dossiers in `works/dossiers/episodes/`:
tt0886997 (S1E1 Pilot), tt0959172 (S1E6 Breakdown), tt0959175 (S1E8 Friendly Fire), tt1062180 (S1E14 The Amazing Howie),
tt1062181 (S1E15 The Healer), tt1065036 (S1E18 Jane 113), tt1083346 (S1E19 What Lies Beneath), tt1082517 (S1E20 The Beast of Bolnar),
tt1082519 (S1E22 Endgame). Fetched: `works/sources/tt0866432/enrich_1.txt` to `enrich_4.txt` (Wikipedia with the episode table,
TVmaze episode guide, Variety and Hollywood Reporter reviews). Dialogue: `subtitle_corpus.py get` for all 22 episodes; all match.

## What was unclear or did not fit

- Sources were thin at episode level: no fan wiki, and TV Tropes and IMDb plot pages gave 403. The episode dossiers rest almost entirely
  on the OPUS dialogue plus one-line summaries from Wikipedia and TVmaze. The subtitles have no speaker labels, so many lines are
  marked "unlabelled", and some plot details are uncertain where the action is not spoken (these are flagged in each dossier).
- The cached series dialogue file `cache/opus/texts/tt0866432.txt.gz` is actually episode S1E14 ("The Amazing Howie"). It matches the
  series but is one episode. The dossier's quotations come from it.
- The dossier cited Variety and THR URLs that were not in `works/sources/`. I fetched them as enrich_3 and enrich_4; its quotes are correct.
- Labels: I used `[dialogue: <episode_id>]` in the series file and `[series enrich_N]` / `[series wikipedia_de]` in the episode dossiers,
  as the brief says. The episodes' own `works/sources/<episode_id>/` folders were not created, because no episode-specific page was saved.

## Questions for the curator

1. **S1E16 "Thanks for the Memories" (tt1065034)**: Jane believes her team has been killed and gives her memories to the dying Neuro
   Simon Connolly. It is a clip show: it replays the pilot's "genetic aberration" briefing, the line about Jane's "genetic structure", and
   the first mention of "Jane 113". It is part of the Vonotek arc but adds no new genetic content. Should it get a dossier? I recommend no.
2. **S1E10 "Portraits of Lauren Gray" (tt0959177)**: a Neuro model stays young by draining the youth of young women, who die of old age.
   Riley reports that doctors ruled out the progerias as "genetic disorders", since "None of the girls' DNA presented any of the expected
   genetic mutations". The team uses DNA tests to find the Neuro, and Seth wonders whether Jane can "reverse whatever dna damage" was done.
   Genetics enters only through the differential diagnosis. Dossier or not? I lean no.
3. **S1E13 "The League" (tt0970081)**: a sniper kills people with Neuro-like powers who test as non-Neuros. Seth worries that "the genetic
   pattern is mutating", and a DNA match identifies the shooter as a Neuro who gave his school friends their powers. Borderline: DNA
   identification plus a suggested mutation. I lean no.
4. **S1E2 "Toy Soldiers" (tt0943738)**: a Neuro reanimates the dead. Seth tells Jane there are "aspects of your genetic structure that are
   a little weird", and one corpse died of "an hereditary cardiovascular condition". These are mentions only. I recommend no dossier.
5. **S1E17 "Playback" (tt1065035)** and **S1E21 "Reflections" (tt1082518)** have only passing lines ("dna is neuro-positive", "twisted DNA").
   No dossier.

All five are listed in the series table as "Genetics mentioned only".
