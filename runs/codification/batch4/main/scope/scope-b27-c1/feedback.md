# Feedback: scope-b27-c1

## Unclear rules

- **Eugenics, persecution of a mutant species (tt2660734).** The rule covers "culling or excluding
  carriers", but not whether a hunt for a rival species, whose hunters also recruit carriers, is
  eugenics. I chose yes: the trait is heritable, the aim is to contain it, and tt3194974 calls the
  head of Ultra "a demented eugenicist".
- **Storyline relevance.** The sheet asks for the relevance of the genetics "to that storyline", so
  a one-episode arc can be central. I followed that reading.
- **Which sources may be read.** `enrich_context.py` also lists Wikipedia texts in `works/sources/`.
  The task allows only the dialogue files from that list, so I did not open them.
- **Paths of the dialogue files.** The script says "dialogue" for each episode but gives no path. I
  found them by file name in `cache/opus/texts/<id>.txt.gz`.

## Evidence problems

- **tt3661784 (1.22, "Son of Man"): wrong dialogue file.** It holds the dialogue of tt3679474
  (1.20, "A Sort of Homecoming"): the same lines in the same order. The finale's own dialogue
  is missing, and the file should be replaced before the episode is coded.
- No enrichment file and no episode dossiers exist. The dossier was enough for the groups; the
  storylines and their episodes come from keyword searches of the dialogue, not from reading whole
  episodes, so an arc's episode list may miss an episode.

## Time

- tt2660734: not measured (no start time was recorded).
