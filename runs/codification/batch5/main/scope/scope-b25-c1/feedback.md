# Feedback, scope-b25-c1

## Unclear rules
- tt0434694, nature versus nurture: the rules side "neither blood nor upbringing: one's own choice"
  with nurture, but do not say whether a story that opposes genes to free choice, with no upbringing
  in it, qualifies for the group at all (the Destiny Plan: "a world where everything is decided by the
  genes that a person is born with"). I took it as qualifying.
- tt0434694, eugenics: "hereditarian social policy" is listed as an example, but the definition speaks
  of controlling who is born or who survives. A plan that assigns jobs by genome fits the example and
  not clearly the definition.
- The sheet does not say how to fill `episodes` for a storyline that spans the whole run, or when the
  episodes are not known. I listed all 50 for the first storyline.

## Thin evidence
- tt0434694: the dossier was enough for the groups and the relevance, not for the episodes of each
  storyline. There is no enrichment file and there are no episode dossiers.
- The dossier does not mention that Rey is a clone (it leaves his identity open). The dialogue settles it.
- The only local dialogue file, `opus_en.txt` (6,913 words, "verified: pending"), covers only the last
  part of the story, though in several episodes' worth of plot, so it looks like a compilation film
  and not an episode. Its source should be checked.
- `enrich_context.py --episodes` marks "dialogue" for all 50 episodes, but no episode dialogue file is
  listed, the three episode ids I tried give "no entry", and I downloaded nothing.

## Departure from the reading list
- I ran one search over the three `wikipedia_*.txt` files in `works/sources/tt0434694/`, which
  `enrich_context.py` lists as sources but the task does not allow. The matching lines I saw added
  nothing to the decision, and none is used as evidence.
- I searched and read the dialogue with the Grep and Read tools instead of `zgrep` (the file is not
  compressed).

## Time
- tt0434694: about 3 minutes (estimate, not timed).
