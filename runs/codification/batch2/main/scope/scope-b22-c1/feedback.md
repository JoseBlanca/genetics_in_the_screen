# Feedback, scope-b22-c1

## Unclear rules
- tt0805960 (Speed Grapher): the sheet says "a series whose premise is genetic is `central` even if some storylines are mentions", while the relevance test asks whether "the story is about it". When the premise (super-powers) has an in-world genetic explanation but the story is about something else (corruption, desire), the two lines pull apart. I chose `relevant`.

## Tooling
- `code/enrich_context.py --episodes` says only "dialogue" per episode, not the file path; I had to read the script to find `cache/opus/texts/<id>.txt.gz`. Printing the path in the episode list would help.
- The OPUS text for tt0938476 (listed as ep. 10, "Suitengu kuru") contains lines the dossier quotes as ep. 13 ("Have you ever heard of Bacterial Research Lab #152?", "Kagura-sama's bodily substances simply triggered your virus"); tt0938458 has some of the same lines. The episode-to-subtitle mapping in OPUS may be off by some episodes; episode attributions in my storylines follow the file ids.

## Thin dossiers
- None: dossier plus dialogue were enough. Shinsen's genetic modification is only in the dossier (not found in the dialogue).

## Minutes per work
- tt0805960: about 12 minutes.
