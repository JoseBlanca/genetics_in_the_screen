# Feedback, scope-b33-c1

## Unclear rules
- tt13173144, Resident Evil: Infinite Darkness. The groups table admits "lab-held or weaponised
  pathogens" to `genetics` but does not say whether the story must give them any genetic framing.
  Here nobody mentions genes, DNA or mutation. I applied the table as written.
- Same work: "Central or relevant" gives "a chase for a weapon" as `relevant` and "the making,
  spread, testing" of the thing as `central`. A conspiracy to make, test and sell a bioweapon has
  some of both. I chose `central`.

## Thin dossiers
- tt13173144: the dossier alone was too thin to decide the relevance. It leaves out Wilson's
  programme, the inhibitor, Jun See and Jason's transformation. The dialogue of the four episodes
  settled it, and I read all of it. There is no enrichment file and there are no episode dossiers.

## Procedure
- `code/enrich_context.py <id> --episodes` says that an episode has dialogue but does not print the
  file's path, and run on an episode id it answers "no entry". To find the files I searched for the
  word "dialogue" in `code/enrich_context.py` itself (a file outside my reading list) and listed
  matching names in `cache/`. They are `cache/opus/texts/<episode id>.txt.gz`.
- While looking for the section to read in `evaluate_titles.md`, I saw the file's `##` headings,
  but not the text of the other sections.

## Minutes per work
- tt13173144: not timed; a few minutes.
