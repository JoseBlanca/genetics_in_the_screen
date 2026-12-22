# Feedback: scope-b22-c2

## Unclear rules

- tt0805960 (Speed Grapher): the sheet says "a series whose premise is genetic is `central` even if some storylines are mentions", while step 3 says backstory genetics that creates the premise is "at least `relevant`". Here the premise (superpowers through Kagura's kiss) is explained genetically, but the story is about the club, money and Suitengu's takeover, not about the genetics. It is unclear whether "premise is genetic" means the premise's *mechanism* is genetic (→ central) or the story is *about* a genetic premise. I chose `relevant` and recorded the doubt.

## Procedure

- `uv run code/enrich_context.py <id> --episodes` shows only "dialogue" or "-" per episode, not the file paths; the paths had to be found by reading `dialogue()` in the script (they are in `cache/opus/texts/<episode_id>.txt.gz`). Printing the paths with `--episodes` would save time.
- The OPUS files for ep. 10 (tt0938476) and ep. 13 (tt0938458) share lines (the DNA-test scene), so the episode assignment of one file may be wrong.

## Thin dossiers

- None too thin to decide; no episode dossiers or enrichment file existed, so the episode-level storylines rest on `zgrep` hits, not on full reading of the episodes.

## Time

- tt0805960: about 12 minutes.
