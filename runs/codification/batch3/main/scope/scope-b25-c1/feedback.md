# Feedback, scope-b25-c1

## Unclear rules

- **Central or relevant for a long series** (tt0965394, Sanctuary). "A series is `central` when its
  genetic being or project is present throughout" fits, because the leading characters are
  gene-altered. The plot of many episodes and of much of seasons 3 and 4 is about other things,
  which points to `relevant`. The rule does not say whether the presence of the beings is enough
  when their genetics is not at work in the episode.
- **Forensics in a long series** (tt0965394, "Folding Man", tt1179695). DNA identification is a plot
  point of one episode of 59. The rule does not say whether one episode is enough for the series.
- **Eugenics in the backstory** (tt0965394, Project Montana, tt1413448). The rule asks for a plot
  element. Here the project is over when the story starts, but its subjects are used in the plot.

## Dossier

- Enough to decide the genetics group. It does not mention the DNA evidence in "Folding Man", the
  parasite in "Fugue" or the "master race" line in "Awakening"; these came from the dialogue.
- No enrichment file and no episode dossiers exist.

## Procedure

- `code/enrich_context.py --episodes` prints "dialogue" for each episode without the path. The files
  are `cache/opus/texts/<episode id>.txt.gz`; the path it prints for the series holds a single
  text, not all the episodes.
- One of my searches (upbringing, bloodline, breeding) used file patterns that were too wide, and
  printed matching lines from the dialogue of other works. None of it was used. A second search
  covered the episodes of seasons 3 and 4 that the first left out, and found nothing on the topic.
- The dialogue was searched by keyword and read around the main hits, not read in full.

## Time

- tt0965394: not measured; the start time was not recorded.
