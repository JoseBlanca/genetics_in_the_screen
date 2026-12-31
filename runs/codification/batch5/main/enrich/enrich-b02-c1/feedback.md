# enrich-b02-c1 feedback

## Unclear or did not fit in the brief
- "Save each page as enrich_<n>.txt with its URL on the first line": `webget.py` prints its `[downloaded] URL` line to stderr, so redirecting stdout drops the URL; I added it with a scratch script.
- A plain `sh script.sh` needs permission in this setting; `uv run script.py` works.
- "About 25 quoted lines per film": short fragments quoted inside sentences make the count ambiguous; files may run near or slightly over it (Per Aspera Ad Astra most of all).

## Thin sources
- tt0527925 (Payload): only one-line episode guides; everything about characters is from unlabelled subtitles.
- tt0404977: two reviews, no encyclopedia article; speakers unlabelled.
- tt0519112: one-line summaries; which scientist says what is inferred.

## Minutes per title
About 1 minute each, by the clock over the whole batch (not timed title by title).

## Questions for the curator
none
