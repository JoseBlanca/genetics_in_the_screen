# Feedback: enrich-b74-c1

## The brief
- The prompt asks for "only the episodes with a story on reproductive"; the brief says that a daily serial gets no chapter dossiers. I followed the brief: tt13322780 (107 episodes, one continuing story) has a dossier and a series file with its arcs, and no episode dossiers.
- The brief does not say how to cite episodes when the sources' numbering (102) and IMDb's (107) differ. I used broadcast dates.
- Recaps retell dialogue in English. I quoted them as the recap's wording, not as dialogue, and said so in the file.
- A donor being questioned about family diseases: I listed it as genetic, "only a mention".

## Too thin
- tt13322780 is well covered as a plot, but the episodes of the IVF itself (14–17 December 2020, 1–12 January 2021) could not be read. Telly Updates answered with error 526 (three tries on three pages, all failed); its archived copies do not include them. Tellyexpress, JustShowBiz and Tellychakkar answered 403. If the Telly Updates server comes back, the pages to read are `story-9-months-ki-<day>-<month>-<year>-written-episode-update/` for 14, 15 and 17 December and 1, 6, 7, 11 and 15 January.

## Fetching
- The recaps came from the Internet Archive through `code/webget.py`, in three parallel batches. `webget.py` spaces requests per process, so the spacing did not hold between the batches; there were no errors.
- `webget.py` printed compressed bytes for serialgossip.com and for some `id_` pages of the Internet Archive; those pages were not used.

## Minutes per title
- tt13322780: about 12.

## Questions for the curator
none
