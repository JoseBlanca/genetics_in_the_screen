# Feedback: scope-b19-c1

## tt0112173, Space: Above and Beyond

**Unclear rules**
- Relevance of a series: "`central` when its genetic being or project is present throughout" against
  "what happens to the plot without it?". The In Vitroes are present all season (two main
  characters), but the main plot is a war against aliens that would stand without them. I followed
  the first rule (`central`); by the second alone it could be `relevant`.
- Artificial gestation: reproductive technology alone belongs to no group. No rule says what to do
  when only secondary sources call the beings engineered and the dialogue speaks of tanks,
  conception, gene pools and batches.

**Dialogue files that do not match their episode**
- Several files in `cache/opus/texts/` seem to hold another episode's subtitles:
  - tt0706380 (listed as "Who Monitors the Birds?") holds the Christmas story, apparently
    "The River of Stars".
  - tt0706378 (listed as "The River of Stars") holds the story of "Stay with the Dead".
  - tt0706372 (listed as "Stay with the Dead") holds the prison camp story, apparently
    "Choice or Chance".
  - tt0706370 (listed as "Ray Butts") repeats "Mutiny" (tt0706365).
  - Judging by the search hits, these pairs also share a text: tt0706361 and tt0706379, tt0706367
    and tt0706369, tt0706371 and tt0706373, tt0706364 and tt0706366. tt0706377 repeats part of the
    Pilot.
- So I found no dialogue for "Who Monitors the Birds?" or "Dear Earth": both storylines rest on one
  dossier line each. Quotes in the JSON are cited by file id.
- "Choice or Chance" (tt0706360) is in the In Vitro arc because of the McQueen and Hawkes talk in
  file tt0706372, lines 303-326, which I take to be from that episode.
- `enrich_context.py` says "dialogue" for each episode but not the file path; I found the files by
  their id.

**Dossier**: enough to decide the groups; thin on the two episodes above, and there are no episode
dossiers or enrichment file.

**Minutes**: about 20 (estimate; the start was not logged).
