# Enrichment test: launch log

2026-12-16. Testing the brief (`docs/agent_docs/enrich_dossiers.md`) on one film and one series
before the trial's enrichment stage (curator's go-ahead). Both are trial works (not in the
100-work draw). Prompts: `E-film/prompt.md`, `E-series/prompt.md`.

| Agent | Title | Model | Status |
|---|---|---|---|
| E-film | *Okja* (tt3967856) | Sonnet | done: 1,643 words, 12 dialogue lines on genetics, 8 dossier corrections (4 real errors); brief fixed after it: search with WebSearch, fandom via webget, no adjectives of our own, unlabelled speakers, ~25 quoted lines |
| E-series | *Stargate SG-1* (tt0118480) | Opus | done in about 16 min: series file 2,733 words, 25 episode dossiers (19,844 words), 47 pages fetched, 3 mislabelled OPUS files found, 5 dossier corrections; brief fixed after it: gzcat, cross-folder labels, screen-only wiki claims, one series per agent |
