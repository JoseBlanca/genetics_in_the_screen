# Feedback, scope-b20-c1

## Rules that were unclear

- **Series relevance** (tt0155425). The rule gives `central` for a genetic being or project "present
  throughout" and `relevant` for "one season or one villain". A recurring scientist in about a third
  of the episodes of a single-season series falls between the two. I chose `relevant`.
- **Mutation by pollution** (tt0155425, S1E2). The rule asks for explicit framing in genetic terms,
  but not how much. Here it is one line ("a sudden and massive mutation of our DNA"). I counted it.
- **Storylines**: the sheet does not say whether to list a doubtful storyline or one without genetic
  terms (S1E6, reanimation). I left S1E6 and S1E12 out and recorded them as doubts.

## Dossiers

None was too thin to decide, but the dossier of tt0155425 used the dialogue of three episodes only.
The dialogue of the others corrects or adds to it:

- S1E13: Inferno's return is explicitly cloning, from a sample of his ashes ("how did you clone
  inferno?"). The dossier says the framing is not stated.
- S1E22: Darcy's dead father is cloned from a hair. The dossier does not mention it.
- S1E21: the Phoenix Institute is called a "genetics lab", and the four villains escape from it.
- S1E2: Hurricane's origin is called a mutation "of our DNA". The dossier lists it as not genetic.
- S1E6: the revival of Breathtaker is reanimation of dead tissue, with no genetic term.

## Procedure

- `enrich_context.py <id> --episodes` marks which episodes have dialogue but gives no file paths, and
  it answers "no entry" for an episode id. I found the files as `cache/opus/texts/<episode id>.txt.gz`
  and looked in the script itself (`code/enrich_context.py`, a search for the path) to confirm it.
- I read the dialogue of S1E19 and S1E22 in full, and the others by word search with the context of
  the main hits.

## Minutes per work

- tt0155425: not timed.
