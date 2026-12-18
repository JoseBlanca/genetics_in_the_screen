# Feedback: enri-p2-b11-c1

Titles: tt0770828 Man of Steel, tt3512956 Spermicide, tt4006604 Arrow "My Name Is Oliver Queen" (an episode with its own entry: single enrichment file, no episode dossiers), tt4404474 Potato Salad, tt0825283 Maximum Ride.

## What in the brief was unclear or did not fit
- For titles that are not scientist stories (Potato Salad, Spermicide, the Arrow finale) the section "How each person doing genetic or scientific work is presented" has few real occupants. I filled it with the person who makes or carries the genetic or biological element (Leo, Glen, Ray Palmer) and said plainly that they are not scientists. A line in the brief saying what to do then would help.
- Subtitle files have no speaker labels, and some (Spermicide, Arrow, Potato Salad) have none at all. The brief's rule "name the speaker only when certain" meant many lines are "unlabelled"; it works, but it makes the "What characters say" section long on caveats.
- Man of Steel's OCR garbling ("Jar-El", "pare-determined") is silently repaired in quotes; the brief does not say whether to quote as written. I quoted the clean text and noted the garble once.
- A series' episode with its own dossier (Arrow tt4006604): `enrich_context.py <id>` printed "(not a series)" and the brief covers it under "episode", which worked.
- The brief's "Do not download subtitles" fit; all five titles had dialogue available (OPUS cache or file), so no "Dialogue wanted".

## Titles whose sources were too thin
- Spermicide (tt3512956): no source folder existed. TMDB and IMDb return 403 through webget; Letterboxd gives only a one-line synopsis and cast names with no roles. The enrichment rests on the dialogue alone. Cast-to-role mapping (who plays Glen and Polly) could not be verified.
- Potato Salad (tt4404474): only two Wikipedia pages plus one German review (Wessels) fetched; the virus is a comic device so little more exists.
- Maximum Ride (tt0825283): the only film-specific sources are wikipedia_en, wikipedia_ru and a Moria review; the search for a fan-wiki page found only novel-based pages, which I did not use (screen only). Dr. Valencia Martinez cannot be tied to any scene.

## Minutes per title (approximate)
- Man of Steel: 20
- Spermicide: 20 (all the work was in the dialogue)
- Arrow episode: 15
- Potato Salad: 12
- Maximum Ride: 18

## Pages fetched
- works/sources/tt3512956/enrich_1.txt (Letterboxd)
- works/sources/tt4006604/enrich_1.txt, enrich_2.txt, enrich_3.txt (Arrow fandom: episode, Alpha-Omega, Matthew Shrieve)
- works/sources/tt4404474/enrich_1.txt (Wessels review)
- Tried and not saved: TMDB, IMDb (403), Screen Rant (no content), maximumride.fandom.com Dr. Valencia Martinez (no film mention), cinehits.de (no new facts).

## Dossier errors worth the curator's attention
- tt0770828: the dossier's claim that Jax-Ur "obtains a blood sample" is not in the cached fandom_1; the "No" to "does Kal-El need to be alive for the Codex to be extracted" in the subtitles conflicts with wikipedia_en's "extraction would be fatal".
- tt3512956: the dossier's "kill those they judge to be making the world worse" is not the order of events (first death is an impulsive strangling); the dossier omits that Polly's paternity is left open by her mother, which complicates its "favours heredity" reading.
- tt0825283: the dossier attributes the chip implantation and the experiments to Jeb, and treats "Dr. Valencia Martinez" as the whistleblower; no source does either.
- tt4404474: "never described in biological terms" is wrong (brain cells, incubation, curable).

## Questions for the curator
none
