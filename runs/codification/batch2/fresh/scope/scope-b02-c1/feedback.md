# scope-b02-c1 feedback

## Unclear rules
- tt3560430 (Cordon): the sheet says "a series whose premise is genetic is `central`", while the relevance test asks "what happens to the plot without it?". For an outbreak story caused by a lab-held pathogen, is the premise "genetic" (so central), or is the genetics only the backstory cause (so relevant, by "Genetics in the backstory that creates the premise ... is at least `relevant`")? I chose relevant; a rule on lab-pathogen outbreak stories (Cordon, 28 Days Later, Containment) would remove the ambiguity.

## Procedure
- `code/enrich_context.py --episodes` marks episodes as having "dialogue" but, for episodes, does not print the file paths; I found them in `cache/opus/texts/<id>.txt.gz` by reading the script. Episodes 2.4 (tt6037140), 2.5 (tt6037144), 2.6 (tt6037146), 2.9 (tt6037152) are marked "dialogue" but are only in the OPUS zip (not in the cache); I did not fetch them, since that writes outside my folder. Episodes 1.4-1.10 have no dialogue.

## Thin dossiers
- tt3560430: adequate for scope; no episode dossiers or enrichment file exist. Season 1's confession is known only from Wikipedia.

## Minutes per work
- tt3560430: about 10 minutes.
