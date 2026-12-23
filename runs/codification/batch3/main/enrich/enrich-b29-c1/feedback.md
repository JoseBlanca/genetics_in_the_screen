# Feedback of enrich-b29-c1 (tt4343108, Blood)

## The brief: unclear or did not fit

- The rule for series with a genetic premise is hard to apply when the premise is a virus. A lab-held virus is in nearly every episode, but a genetic act or claim is not. I gave a dossier to an episode only when heredity, mutation, stem cells, telomerase, the virus's genes, the engineered antibody or the first/last episode of the arc carried a scene (11 of 20). Episodes with only virus, blood or drug-trial scenes are listed in the table without a dossier.
- "Search the dialogue rather than reading it whole" does not go with a synopsis of the whole episode in order when no episode guide can be fetched. I read whole the dialogue of the 11 episodes with a dossier, and of episode 11.
- Saving pages with a shell redirect was refused (it needed approval), so I saved the seven pages with the Write tool: the URL, a line with the title, and the paragraphs of the article that bear on the series, not the whole page. `manifest.json` of the source folder was not changed. An `--out` option in `webget.py` would solve it.
- `webget.py` fails with a UnicodeEncodeError on a URL with non-ASCII letters (Korean Wikipedia); I did not try again with the URL percent-encoded.

## Thin sources

- No synopsis by episode could be fetched: HanCinema and MyDramaList give 403, D-Addicts a waiting page. The episode dossiers rest on unlabelled subtitles, one review (episodes 17 to 20) and six Korean press articles. Silent action may be missing.

## Checks

- Every quoted phrase was compared by script with the dialogue and the saved sources (`scratch/check_quotes.py`). Those left over are quotes from the dossier, lines cited from another episode, and two words translated from Korean (marked). The script checks wording, not speakers or source labels.
- Dialogue: 12 episode files read whole, 8 searched and read in part; all match. `cache/opus/texts/tt4343108.txt.gz`, filed under the series, is episode 11 in another translation.

## Minutes per title

- tt4343108: about 9 minutes.

## Questions for the curator

Episodes with a dossier that may not belong:
- Episode 2 (tt5071650): the genetic content is one scene, the mother's video that says Ji-sang was infected because he was born to infected parents (transmission at birth, not genes).
- Episode 12 (tt5071680): the research team explains that the virus slows ageing through telomerase; the rest is a cancer operation and whether to prolong a life with infected blood.
- Episode 16 (tt5071702): the genetics is Ri-ta's fear of the family's hereditary illness, and the antibody as a source of a cure.

Episodes without a dossier that may belong:
- Episode 5 (tt5071658): flashback in which Jae-wook quarrels with his teacher and injects himself with the virus; Ji-sang and Hyun-woo argue over reviving the antibody VTH-16. No genetic claim, but it is the origin of the villain's research.
- Episode 10 (tt5071674): Ji-sang learns that his parents worked on the virus with Dr. Jung; the mother's words on infection by birth are repeated.
- Episode 11 (tt5071684): Jae-wook defends his vaccine research; one line says that any component of the virus can cause mutation.
