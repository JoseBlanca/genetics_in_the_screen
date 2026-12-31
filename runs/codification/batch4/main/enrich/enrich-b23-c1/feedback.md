# Feedback: enrich-b23-c1 (tt0390708, Geneshaft)

## What was unclear or did not fit

- `enrich_context.py <id>` prints "dialogue: none" for the series although 12 of its 13 episodes have usable dialogue; it shows only with `--episodes`.
- In a series where the whole society is engineered, almost every scene has a line on Skills or gene types. I gave a dossier when a genetic claim or act carries a scene, plus the first and last episode.
- The arcs overlap in the same episodes, so the table lists some episodes under several arcs.
- The brief's rule of a source label after every claim does not suit "Uncertainties": lines there that report an absence have no label.

## Dialogue

- **tt2215186 (episode 13) is mislabelled**: `cache/opus/texts/tt2215186.txt.gz` is byte for byte the text of episode 3 (tt2215166). The finale's dialogue is wanted.
- Episodes 1 to 12 match.
- The subtitles have no speaker labels. Speakers were inferred from the scene; doubtful ones are marked "unlabelled".
- Quotes were checked by script against the dialogue files (`scratch/check_quotes.py`): all found. One differs only by a typing error in the subtitles ("thejob").

## Thin sources

- Episode 13: only a two-sentence official synopsis, the publisher's text for the DVD and character lists. Its dossier is short, and how the story of Oberus and of the engineered society ends is not known. The coder should not infer the ending.
- Refused or failed: TV Tropes, DVD Talk, Star Crossed Anime Blog, AnimeClick, Anime-Planet, Sakuhin Database; Anikore came back empty.
- A search result summarised a JustWatch synopsis of episode 13 (rings around the sun, Mir confronts Mika). The page I fetched does not have it, so it is not used.

## Minutes

- tt0390708: about 10 minutes.

## Questions for the curator

- **tt2215162 (episode 2, "The Ship Who Sang")**: the crew escapes the falling station and fails to save an escape pod; Mir claims the pilot's place and scorns Mika as a white. Listed as "genetics mentioned only". Does Mir's claim count as a genetic claim that drives a scene?
- **tt2215188 (episode 7, "Ring World")**: a fight with the Rings, the captain's collapse, and the suspicion that Mika hides a program. Two passing lines on DNA. Listed as "genetics mentioned only"; the collapse is explained by his gene code only in episode 8.
- **tt2215196 (episode 10, "The Men Women Don't See")**: Mario kills Jean Gedoux, who ranks people by their DNA. It has a dossier, but the genetics lies only in the motive and in the talk of the characters.
