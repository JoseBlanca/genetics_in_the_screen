# Feedback: enrich-b18-c1

## The brief

- "The first and last episode of each arc get one too": I took the arc to begin in episode 2, where the genetic story starts, and wrote no dossier for episode 1, which only sets up the message and the computer. The brief does not say what to do with a prologue that has no genetics.
- The subtitles have no speaker labels. Exchanges between several scientists are often impossible to attribute; those lines are marked "unlabelled".
- `webget.py` prints the URL to stderr, so a page saved with `>` lacks the URL line the brief asks for; I added it by hand.
- The OPUS file under the series id (tt0172086) is a copy of episode 1. It matches, but does not cover the series.

## Thin sources

- tt0172086: the dialogue is complete for the five episodes, in an English fan translation. The rest is Italian Wikipedia and one good fan guide (serietv.net, with character descriptions). The reviews at davinotti.com, IMDb and torinoscienza.it refused automated reading. No scholarly or press criticism was found.

## Minutes per title

- tt0172086: about 6 minutes (15:52 to 15:58), series file and four episode dossiers.

## Quotes

- Every dialogue quotation was checked by script against the subtitle files (`scratch/check_quotes.py`). Episodes 2 to 4 have about 30 quoted strings from the dialogue each, slightly over the 25 of the brief; many are fragments of a few words. Quotations from the Italian pages are my translations.

## Questions for the curator

- S1E1 (tt1553434), no dossier written: a radio telescope receives a message, Fleming reads it as the design for a computer, and spies seek the secret. It opens the whole story but has no genetics. Should the first episode of a serial get a dossier in such a case?
