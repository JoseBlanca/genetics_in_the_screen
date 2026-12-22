# Exploration

Free exploratory analyses, one folder per topic (`runs/explore/<topic>/`), as plain scripts the curator
reads the results of. They read the snapshot `results/why_they_fear_us/v1/inputs/` (codings tables and
draws), never `works/codings/` directly. Nothing here is a result.

An exploration worth keeping is promoted: a module in `code/analysis/` with a test (`coding` skill),
reviewed (`reviewing-code` skill), added to `ANALYSES` in `code/why_they_fear_us.py`, so that
`uv run code/why_they_fear_us.py` regenerates it with every new batch (the curator, 2026-12-22).
