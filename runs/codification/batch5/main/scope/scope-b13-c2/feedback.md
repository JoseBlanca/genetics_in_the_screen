# Feedback, scope-b13-c2

## Unclear rules

- **Eugenics and private selective abortion** (tt13696224, *Dr. Storks* 2.10). The definition says
  "ridding it of a heritable trait, by controlling who is born", for a people or a line. It does not
  say whether a couple's own decision after a prenatal test can count when the characters themselves
  discuss the "selection of life" and fear that "children with Down syndrome will vanish". I chose no.
- **Central or relevant in sequels** (tt3450958, *War for the Planet of the Apes*). The rule puts
  "the spread of the genetic thing drives the main conflict" under `central` and "it only creates the
  threat" under `relevant`. Here the virus drives the antagonist's side and a mystery, while the
  hero's plot is revenge and escape. Both readings fit; I chose relevant.
- **Mutant heroes** (tt3949660, *Out of the Shadows*). A series is `central` when lab-made mutants are
  present throughout. It is not said whether this also applies to a film whose heroes are mutants but
  whose conflict is something else. I applied the film rule and chose relevant.
- **Nature versus nurture as a "main topic"** (tt3743126, *Sharktopus vs. Pteracuda*). The question is
  explicit but takes two short exchanges. I read "main topic" strictly and left it out.

## Thin dossiers or sources

- tt3450958: the dossier does not say where the virus or the apes' intelligence come from. The listed
  dialogue file (`works/sources/tt3450958/dialogue/opus_en.txt`) is mostly the director's commentary
  track, with only a few lines of the film. It should not be quoted as film dialogue, and a proper
  subtitle file is needed.
- The other four dossiers were enough, with the dialogue.

## Procedure

- I searched the dialogue by words and read around the hits; I did not read any file in full.
- `opus_en.txt` files are plain text, so I searched them with the Grep tool instead of `zgrep`.
- A first `awk` command to print the scope section was refused, so I read the section by line range.
  To find the range I listed the `##` headings of `evaluate_titles.md`; I read no other section.

## Minutes per work

Not timed. The five works were read and searched together, in a few minutes overall.
