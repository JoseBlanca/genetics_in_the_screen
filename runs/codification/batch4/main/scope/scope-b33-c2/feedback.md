# Feedback, scope-b33-c2

## Unclear rules
- tt13173144 (Resident Evil: Infinite Darkness): "lab-held or weaponised pathogens" qualify as
  `genetics`, but the rules do not say whether this holds when the story never uses a genetic term.
  I applied it literally. The radiation ruling does ask for explicit genetic framing, so a line
  saying that pathogens need none would help.

## Thin dossiers
- tt13173144: the dossier alone was too thin to decide. It does not say who made the virus or why, and
  gives nothing on Shen May, Jason or Wilson. The decision rests on the dialogue of the four episodes,
  read in full. There is no enrichment file and there are no episode dossiers.
- The dossier calls Shen May a scientist and Jason a local fighter in Penamstan. In the dialogue she is
  a US Army warrant officer and then an agent, and he is a US Army soldier (the Mad Dogs unit) and
  then an agent.

## Procedure
- `code/enrich_context.py <id> --episodes` only says "dialogue" for an episode, without the path, and
  fails on an episode id ("no entry"). I found the path (`cache/opus/texts/<episode id>.txt.gz`) by
  searching the script itself with grep, and also ran the `--help` of `code/subtitle_corpus.py`;
  neither file is on the reading list. Printing the path would avoid this.

## Minutes per work
- tt13173144: not timed; the start time was not recorded.
