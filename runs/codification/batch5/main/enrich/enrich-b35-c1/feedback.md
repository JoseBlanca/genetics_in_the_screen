# Feedback, enrich-b35-c1

Title: tt14502728, The Imperfects (2022), 10 episodes. About 8 minutes in all (02:45 to 02:53).

## The brief
- "About 25 quoted lines per film or episode" does not say whether short fragments and single terms count. The episode dossiers have 24 to 33 quoted strings each, counting titles, terms and phrases from critics; most are fragments of a line. The series file has 73, spread over ten episodes and six articles; the brief gives no figure for a series file.
- For a serial with one continuing story, "a genetic act or claim drives at least one scene" selects every episode. The ten dossiers therefore overlap with the arc told in the series file.
- `webget.py` prints the URL on stderr, so a page saved with `>` lacks the URL line the brief asks for; I added it by hand. An option to save with the URL would help.

## Sources
- No episode-by-episode recap and no fan wiki found. The synopses rest on a full reading of the dialogue, checked against the season recap (highonfilms) and the TVmaze guide. Wordless action is inferred, and marked so.
- Not fetched: the Netflix cast article (incomplete response), Pajiba (403), a guessed fandom address (404).
- Subtitles seldom name the speaker; doubtful attributions are marked "from the scene" or "unlabelled".

## Checks
- `scratch/check_quotes.py` compares every quoted string with the dialogue: all are found, except titles and the words of critics or of the dossier.

## Dialogue
All ten files in `cache/opus/texts/` match their episodes.

## Questions for the curator
none
