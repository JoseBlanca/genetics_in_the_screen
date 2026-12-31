# enrich-b02-c1: feedback

## Unclear or did not fit
- Scientists of another field (the physicist in The Clones): "each person who does genetic or other scientific or medical work" was read as including them.
- The Bees dossier cites four web pages that are not in `works/sources/tt0075620/` (only the two Wikipedia pages are cached), so its claims cannot be checked without fetching them again.
- `uv run code/webget.py` output starts with no URL, so saving a page needs the URL written first by hand. A small helper script was refused by the permission mode; `echo URL > file && webget >> file` worked.
- A failed fetch leaves a file holding only the URL; the two made here were removed. So `works/sources/tt0070222/` has `enrich_1` and `enrich_3` and no `enrich_2` (renaming was not permitted).

## Sources
- Thin on characters: The Clones (no speaker labels, one actor for several parts) and Blackenstein (no contemporary critics).
- Refused or failed: rogerebert.com (403), dvdtalk.com (403), catalog.afi.com (403), gravereviews.com (certificate).

## Minutes per title
About 1 per title by the wall clock (18:16 to 18:19 to the last enrichment file), reading and writing together; The Bees and The Incredible Hulk took longest (long dialogue).

## Questions for the curator
none
