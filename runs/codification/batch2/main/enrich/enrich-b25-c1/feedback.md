# enrich-b25-c1: feedback

Title: tt6656238 The Rain (series, 20 episodes). Took about 10 minutes, with four forks writing five episode dossiers each in parallel. I wrote the series file and checked the forks' files: all eight sections are present in each, and each has a dialogue check.

## What in the brief was unclear or did not fit

- **Scope rule.** I applied "engineered pathogen on screen through the series, so every episode gets a dossier". The virus is said to be created by Apollon (fan wiki; Sten in 3.3: "I created the rain"). Frederik injects his son with it in a flashback. Rasmus, the carrier with powers, is in all 20 episodes. Season 2 maps the virus's "controller genes", and season 3 makes virus-carrying humans. The alternative is the Cordon rule: "lab-made virus behind an outbreak, its making never shown". That would give dossiers only to the episodes with genetic content (about 1.1, 1.6–1.8, 2.1–2.3, 2.5–2.6 and 3.1–3.6) plus the arc ends. The fit is not clean: no source says in words that the virus was genetically engineered, and how it was made is never shown, only its injection and later its gene mapping. The curator may want to rule.
- **Quote count.** Several season 3 dossiers quote the same line in both "Genetic elements" and "What characters say about genetics". The raw count of quotes is 29–34 in 3.3–3.5, but counted once each it is about 25–28. The session may want to trim.
- **Bash.** Shell loops and variable use were blocked in this environment, so I extracted the dialogue with a small `uv run` script in scratch. A note in the brief that `subtitle_corpus.py get` output can be grepped with the Grep tool only after extraction would help.
- **Series dialogue file.** `works/sources/tt6656238/dialogue/opus_en.txt` is the dialogue of episode 1.2 only. This is noted in the series file.

## Titles whose sources were too thin

- None. The episode synopses on French Wikipedia and the fan wiki's episode pages (detailed for seasons 2–3, short for season 1) were enough. The fan wiki's "Virus" page fetched empty.
- Sten's briefing (1.7) and his investor pitch (1.8) are absent from the subtitle files.

## Questions for the curator

- Is The Rain an "engineered pathogen" premise, which gives all 20 episodes dossiers as written, or a backstory-only virus under the Cordon rule? (See above.)
- Episodes where genetics is only the setting, if the Cordon rule is chosen:
  - 1.2 "Stay Together" (tt7938134): Simone joins the survivors and finds a clue that Frederik went to Apollon in Sweden. Virus only as the danger of the rain.
  - 1.3 "Avoid the City" (tt7938146): a rainstorm in Copenhagen, Rasmus stabbed, a map of the quarantine zone.
  - 1.4 "Trust No One" (tt7938150): an Apollon doctor blames Frederik for her children's deaths and tries to poison Rasmus.
  - 1.5 "Have Faith" (tt7938448): a cannibal cult in a manor. An Apollon employee blames Apollon for the end of the world and injects himself with the virus.
  - 2.4 "Save Yourself" (tt10124652): Rasmus and Sarah on the run at an amusement park, the nanocapsule-removal facility. No research.
