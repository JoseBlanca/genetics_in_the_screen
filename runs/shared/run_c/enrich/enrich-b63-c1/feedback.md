# Feedback: enrich-b63-c1

## The brief
- The prompt asks for "only the episodes with a story on this field: reproductive"; the brief says that a daily serial gets no chapter dossiers. This is a daily telenovela, so I followed the brief: series dossier and series enrichment, arcs with their chapters, no episode dossiers.
- The brief does not say what to do when an episode guide's numbering may differ from IMDb's. Pluto TV has 132 episodes numbered between 1 and 150; IMDb has 171. I give Pluto TV's numbers and say so in both files.

## Tools
- `webget.py` fails on URLs with unescaped accents (UnicodeEncodeError); percent-encoded they work.
- `webget.py` obeys a Retry-After of 3600 s (c21media.net), which blocks an agent; I stopped that fetch and did without the page.
- Pluto TV's `/season/1/` page lists every episode's summary; the show page stops at episode 58.

## Too thin
- tt3376556, partly: the premise and the chapters to 150 are covered (one or two sentences each); the last twenty or so are not, except for a preview and a review. Who gives the kidney and how Sofía ends are unknown. No dialogue, so the presentation of the doctor rests on summaries.

## Minutes per title
- tt3376556: about 9.

## Questions for the curator
- No episodes in doubt. One plot in doubt as to its field: in ep. 141 "the tests" show that Gabriel is not the father of the child Angie was expecting. The kind of test is not stated; I listed it as genetic, uncertain.
