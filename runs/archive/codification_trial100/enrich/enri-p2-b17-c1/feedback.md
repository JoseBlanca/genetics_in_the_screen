# enri-p2-b17-c1 feedback

Title: tt1160699 Yasha (2000), series, 11 episodes. About 40 minutes.

## What was done
- `works/dossiers/tt1160699.enrichment.md` (series file, one premise arc covering all 11 episodes).
- 11 episode dossiers in `works/dossiers/episodes/` (tt2165515, tt2165509, tt2165507, tt2165503, tt2165499, tt2165511, tt2165497, tt2165495, tt2165505, tt2165513, tt2165501): the premise is genetic, so every episode got one.
- Pages saved: `works/sources/tt1160699/enrich_1.txt` (ja.wikipedia), `enrich_2.txt` (Baidu Baike), `enrich_3.txt` (TVmaze), `enrich_4.txt` (TheTVDB season list).

## Dialogue verdicts (for the session to apply)
- `cache/opus/texts/tt1160699.txt.gz` (series id): **does not match the series as a whole; it is episode 11 (tt2165501)**. Content: Ken's last stand, the "Mima Hoshi" tree, Rin's birthday "present", "9 months later", the translator credits. Episode 11 has no file of its own (not in the OPUS corpus). Consider re-filing it under tt2165501.
- Episodes 1–10 (`cache/opus/texts/<episode_id>.txt.gz`): all match their episodes (checked against the Japanese episode titles and the story order).

## What was unclear or did not fit
- Thin sources: no per-episode summaries exist online that I could reach (mydramalist and allcinema 403; d-addicts behind a bot check; TVDB and TVmaze list titles only). The episode synopses rest almost entirely on unlabelled English fan subtitles, so speaker attribution is inferred from the scene; each dossier says where.
- Labelling the series-id subtitle file inside the episode-11 dossier: the brief's label rules do not cover a file stored under the series id but belonging to an episode. I used `[series dialogue]` in the episode dossier and `[dialogue: tt1160699]` in the series file, and explained it in each file's header.
- Many episode files begin with a "previously" recap and end with a preview of the next episode; I noted this where it could confuse which episode a line belongs to (the original dossier misplaced a line this way).
- For a series where one premise arc covers every episode, the "arc" paragraph and the eleven synopses overlap a lot; the brief seems to want both, so I wrote both.

## Questions for the curator
none (the premise is genetic throughout; all episodes carry the story). One note relevant to the earlier "nature and nurture" discussion: episode 5 (tt2165499) has an explicit upbringing-versus-sameness exchange between Rin and Amemiya, and Rin tells Moichi either twin could have grown up in the other's place.
