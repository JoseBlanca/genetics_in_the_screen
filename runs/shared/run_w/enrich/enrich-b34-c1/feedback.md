# Feedback: enrich-b34-c1

## Brief
- `enrich_context.py` lists no `enrich_<n>.txt` pages under "sources" (Breeder, Night of the Two Moons, Naani, Mixed Blessings show none), although the dossiers cite them; they are in `works/sources/<id>/`.
- Saving fetched pages: piping webget through `sed` needed approval, so the new pages (tt6034002 enrich_10 to 12, tt0113832 enrich_4) start with "[cache] <url>" on the first line.
- webget output for tt6034002 enrich_10 to 12 is cut at the `--max-chars` limit and includes site menus.

## Too thin
- tt6034002 The Night of the Two Moons: no source tells the ending; no dialogue.
- tt0113832 Mixed Blessings: one plot summary, garbled on Jane; no dialogue.

## Minutes per title (estimates, not timed)
Breeder 3, Night of the Two Moons 3, The Switch 2, Naani 3, Mixed Blessings 2.

## Questions for the curator
none
