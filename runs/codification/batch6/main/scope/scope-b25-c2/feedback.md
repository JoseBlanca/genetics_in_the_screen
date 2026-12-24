# Feedback, scope-b25-c2

## Unclear rules
- tt0760437 (Ben 10): "A series is `central` when its genetic being or project is present throughout". The Omnitrix is in every episode, but only about a dozen episodes say it works with DNA. The rule does not say whether the being must be presented as genetic throughout, or only be present once its genetic basis is stated. I took the second reading (central).
- The sheet asks for storylines with "an arc, or a single episode", but not whether to list every episode where a device appears or only those with the genetic content. I listed only the latter.

## Source problems (tt0760437)
Three OPUS files do not hold the episode they are labelled with, judged from their content:
- `cache/opus/texts/tt1093927.txt.gz` (Big Fat Alien Wedding): Rook, Undertown and Dr. Chadwick throughout, no wedding. Apparently an episode of Ben 10: Omniverse. Its lines on erasing alien DNA were not used.
- `cache/opus/texts/tt1119844.txt.gz` (Ready to Rumble): apparently Secret of the Omnitrix, Part 2 (tt1159742), listed as having no dialogue.
- `cache/opus/texts/tt1127383.txt.gz` (Ken 10): apparently Secret of the Omnitrix, Part 3 (tt17544392), listed as having no dialogue.

So there is no usable dialogue here for the three labelled episodes, and I cannot say whether they have genetic content.

## Dossiers too thin
- tt0760437: enough to put it in scope, but it leaves open whether the Omnitrix is genetic. The dialogue settles it (tt0803905, tt0803910). There are no episode dossiers and no enrichment file.

## Method
- The episode dialogue was searched for genetic terms and read around the hits, not read in full (the first episode was read in full).
- `enrich_context.py --episodes` says which episodes have dialogue but does not print the paths; they were found in `cache/opus/texts/<episode id>.txt.gz`.
- One search used filename wildcards that also matched a few files of other titles in that cache; nothing from them was used.

## Minutes per work
- tt0760437: not measured (the start time was not recorded).
