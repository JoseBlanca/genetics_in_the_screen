# Feedback, split-b06-c2

## tt0289800 The Clone

- **Minor arcs beside a dominant one.** Sheet section 2 gives a threshold for stand-alone episodes (a genetic act or claim drives the plot) but none for a minor arc. The disputed DNA test (ch. 71-80) and the paternity suit (ch. 203-219) have only a few lines each in the enrichment. I kept both, because each has its own conflict that turns on a DNA test.
- **No episode dossiers.** The enrichment says "none (daily telenovela, coded from the series file)". The arcs therefore have empty `episodes` lists, with the chapter ranges in the doubts. **The check still fails on this:** it rejects an empty list ("episodes must be a list of episode ids") and also the series id ("has no episode dossier"). No true value passes, and I did not change the basis to `whole` only to pass it. The check needs a case for arcs without dossiers, or the coordinator must decide what to put here. The rules do not say how to record a range when there are no dossiers.
- **Thin evidence.** For the disputed test, the sources do not say whose DNA was tested. For the paternity suit, they do not say what kind of insemination was used.

Minutes: about 2 (an estimate, not timed).
