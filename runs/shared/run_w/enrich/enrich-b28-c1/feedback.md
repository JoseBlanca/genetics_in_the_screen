# Feedback, enrich-b28-c1

## Mistakes of this agent (please check)
- I did not notice that all five enrichment files already existed and wrote a new one over `tt14793910.enrichment.md`. I restored it by copying `runs/shared/run_c/dossiers/tt14793910.enrichment.md`; that the run_w original was identical to it is inferred from the other four being so. My other two attempted overwrites never ran (`cmp` showed run_w = run_c before my additions).
- I overwrote `works/sources/tt0103157/enrich_1.txt` (a hellnotes page) with a dreadcentral page. Restored by re-reading the hellnotes URL through webget (cache); its length or spacing may differ from the first save. The dreadcentral page is now `enrich_4.txt`.

## Brief
- The command and the prompt ("to be completed") do not say that an enrichment file already exists, and `enrich_context.py` listed neither it nor the `enrich_*.txt` sources. Showing both would prevent overwrites.
- The existing files predate `medical_research` (added for The Unborn).

## Dossiers
- `tt0103157.md` (local model) omits the abortion, Brad's knowledge of the altered sperm and the confrontation with Meyerling; the enrichment's corrections say so.

## Too thin
- tt6539420 Buying A Man: one full synopsis, no dialogue. Further review sites failed (certificate error, 403).

## Minutes per title
Not timed.

## Questions for the curator
none
