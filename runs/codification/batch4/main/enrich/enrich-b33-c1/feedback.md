# Feedback: enrich-b33-c1 (tt19899752, The Fortress)

**Status: complete, in two runs.** A safety classifier stopped the first run partway; the second run
found its files and finished the work.

## Done
- First run: episode dossiers `tt22990768` (1.1) and `tt23836920` (1.3); pages `enrich_1` to `enrich_7`.
- Second run: the series file `works/dossiers/tt19899752.enrichment.md`; episode dossiers `tt23836924`
  (1.4), `tt24657414` (1.5), `tt25816504` (1.6), `tt25816510` (1.7); page `enrich_8`; the URL put on
  the first line of every saved page.
- The first run's two dossiers were read against the dialogue and left as they were.
- 1.2 (`tt22990772`) was read; its dialogue has no genetic scene, so it has no dossier.
- `scratch/check.py` looks up every quoted string of the seven files in the dialogue and the saved
  pages. The only ones not found are quotes from the old dossier, one episode title and one word
  translated from German ("soap-like").

## Dialogue checks
`cache/opus/texts/<id>.txt.gz` for all seven episodes: matches (characters and plot agree with the
episode guide). The 1.1 file reads as a translation of the French subtitles.

## The brief
- Clear. The sources outside the dialogue are thin: no episode recaps were found, only short guides
  and reviews, so what is only seen on screen may be missing from the synopses.
- The files have no speaker labels; several officials stay unnamed.
- Not readable: IMDb and prisma.de (403), allyourscreens.com (503); fernsehserien.de's episode guide
  came back empty.
- Minutes: about 6 for the second run; the first was not measured.

## Questions for the curator
- 1.5 "Black Level" (`tt24657414`): Esther, under arrest, is pressed to work for the state and
  answers that the plague came from the vaccine. No scene shows a DNA test or how the vaccine was
  made. Its dossier was written because that claim drives her scenes; drop it if this is not enough.
