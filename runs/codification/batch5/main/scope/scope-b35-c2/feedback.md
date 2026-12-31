# Feedback of scope-b35-c2

## Rules that were unclear

- **Eugenics by altering living people** (tt14502728, The Imperfects). The definition says "by
  controlling who is born or who survives", but its examples include "programmes to make a superior
  race". Sarkov wants to rewrite the genome of the whole living species (1.5, "My homo superior";
  1.10, "the rise of a homo superior", answered by Burke with "dabbling in eugenics"). I put it in
  `eugenics`, since the aim is a people and not individuals. The rule could say so explicitly.
- **Relevance per storyline** (tt14502728). The sheet asks for the relevance "to that storyline",
  but in a series whose premise is genetic nearly every storyline comes out central or relevant. I
  used `central` where the storyline is about the altered cells, and `relevant` where they explain
  it but the plot is about something else (Burke and Finch).

## Procedure

- `code/enrich_context.py tt14502728 --episodes` marks the ten episodes as having dialogue but does
  not print the paths, and the episode ids give "no entry". I used `cache/opus/texts/<id>.txt.gz`.
- I searched the dialogue of the ten episodes by keyword and read around the hits; I did not read
  any episode in full. The episodes listed for each storyline rest on those hits and on the dossier,
  so an episode where a storyline appears without the searched words may be missing.

## Dossiers too thin to decide

- None. The dossier of tt14502728 read only the subtitles of episode 1 and does not mention eugenics
  or "homo superior"; the dialogue of 1.5, 1.8 and 1.10 settled that. There are no episode dossiers
  and no enrichment file.

## Minutes per work

- tt14502728: about 2 minutes.
