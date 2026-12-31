# Feedback: enrich-b01-c1

## What was unclear or did not fit

- Both titles are one story of a series. The context command calls them "film" and says "dialogue: none" for tt12923632, although its six episodes are in the OPUS corpus under their own ids (they are in the story file).
- Dead Ringers: the older notes separate "Elliot's embryos" from "Beverly's child". The embryos Elliot prepares for Beverly in episode 1 belong to the second story; here they are only mentioned.
- Dead Ringers: Elliot's "research on miscarriage" and the implantation in Lenka were given a row for `medical_research` as well as `reproductive`, with what is said and what is shown kept apart. The coder has to decide whether the first is enough for the field.
- The limit of about 25 quoted lines is written per film or episode; for a story over six episodes I took it as per episode and stayed well below.
- `webget.py` writes its status line apart from the page, so the URL had to be added by hand to the first line of the saved pages.

## Too thin

- tt1671173 (Majka): no dialogue; chapter summaries only. The acts, their result and the ending are clear, but the scene of the insemination, the words of Dr Kowalewska in court and the outcome of the paternity case are not told.

## Minutes per title

Both were done together, about 6 minutes in all; not measured apart.

## Checks

- The six dialogue files of Dead Ringers were read in full. `scratch/check_quotes.py` looked for the quotations on the lines that cite dialogue: all are in the episode cited, except five that are quoted from other sources and cited to them.

## Questions for the curator

None.
