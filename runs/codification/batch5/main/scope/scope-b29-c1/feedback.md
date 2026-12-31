# Feedback, scope-b29-c1

## Unclear rules
- **Storylines of DNA identification only** (tt5296406, Leo's paternity, 1.5 to 1.9; Seth's daughter,
  season 3). The sheet asks for storylines "with genetic or eugenic content". The rules say DNA
  identification is part of the genetics when a title has other genetics, but not whether an arc whose
  only element is a paternity test gets its own storyline. I listed both.
- **Relevance of a storyline "to that storyline"** (tt5296406, Emily's test in 3.4). A small subplot
  that is wholly about a genetic test could be `central` to itself or a `mention` in the series. I used
  `relevant`.

## Procedure
- `code/enrich_context.py tt5296406 --episodes` says "dialogue" for each episode but gives no path, and
  the episode ids alone answer "no entry". For the series it says to run `subtitle_corpus.py get`, which
  I did not run. I located the files by name in `cache/opus/texts/<id>.txt.gz`. To learn why no path was
  shown I also searched `code/enrich_context.py` for the words "dialogue" and "subtitle", which is
  outside the reading list.
- There is no enrichment file and there are no episode dossiers for this series.

## Thin dossiers
- None. The dossier says that nothing in its sources connects seasons 1 and 2 to genetics; the
  dialogue adds the paternity test of season 1, which it does not mention.

## Limits
- The dialogue was searched by keyword and read around the hits, not read whole.

## Minutes per work
- tt5296406: not timed; no reliable figure.
