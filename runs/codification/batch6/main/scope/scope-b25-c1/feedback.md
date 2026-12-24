# Feedback, scope-b25-c1

## Unclear rules

- tt0760437 (Ben 10), "Relevance": the rule makes a series `central` when its genetic being or
  project is present throughout. It does not say what to do with a device that is present throughout
  but whose genetic basis is stated only now and then. I chose `central`.
- tt0760437, `forensics`: the rule lists crime, paternity, relatives and remains. It does not say
  whether finding a living person by the DNA signature left on an object counts. I included it.

## Evidence

- The dossier was enough for the groups, but says that the genetic nature of the Omnitrix is not
  explicit. The episode dialogue settles it (tt0803905, tt0803910). There are no episode dossiers
  and no enrichment file.
- Some OPUS files hold a different episode from the one their id names:
  - `tt1093927` (Big Fat Alien Wedding) holds an episode of a later Ben 10 series (Rook, Undertown,
    a Highbreed device that rewrites the aliens' genetic codes). Not used: it would add a false
    genetic storyline.
  - `tt1119844` (Ready to Rumble) and `tt1127383` (Ken 10) appear to hold later parts of Secret of
    the Omnitrix (Myaxx, Azmuth, the self-destruct countdown). I assigned that content to
    tt1159742 and tt17544392, which have no dialogue of their own.
- I searched the episode dialogue for genetics words and read around the hits; I did not read the
  episodes in full. The dialogue of the real tt1093927, tt1119844 and tt1127383 was not available,
  so genetic content there could be missing.

## Procedure

- `enrich_context.py --episodes` says that an episode has dialogue but not where the file is. The
  files are in `cache/opus/texts/<id>.txt.gz`; I took the path from the script's code and the help
  of `subtitle_corpus.py`.
- To find that path I searched `code/enrich_context.py`, and I listed the headings of
  `evaluate_titles.md` to locate the scope section. Both are outside the reading list.

## Minutes per work

- tt0760437: not measured (the start time was not recorded).
