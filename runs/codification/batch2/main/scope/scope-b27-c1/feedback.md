# Feedback: scope-b27-c1

## Unclear rules

- **Eugenics without reproduction control** (tt9288892, Cagaster of an Insect Cage). The rule defines
  eugenics as "improving a population by controlling who reproduces". The villain Adham does not
  control reproduction: he triggers the susceptibility gene so carriers turn into bugs and die out,
  leaving "a world with only sorted people" whose children will not "become bugs". I read this as
  hereditarian social policy (purging gene carriers for the sake of later generations) and coded
  `eugenics`; a stricter reading of "who reproduces" would leave it out. A line in the rules on
  purges of carriers (extermination rather than sterilisation) would settle it.
- **Series relevance when the genetics is a mid-series reveal.** Episodes 1-6 do not name the
  genetics; episode 7 reveals it and it drives episodes 7-12. The sheet says a series with a genetic
  premise is `central`, but not whether a premise revealed halfway counts. I chose `central`.

## Thin dossiers / tools

- No episode dossiers and no enrichment file for tt9288892. The dossier draws on one review plus
  episode 7's dialogue; I added hits from episodes 8, 9 and 12 by `zgrep`. Enough to decide.
- `code/enrich_context.py --episodes` marks each episode with "dialogue" but does not print the
  dialogue file paths, and running it on an episode id fails ("no entry"). I found the files by name
  (`cache/opus/texts/<episode_id>.txt.gz`). Printing the paths would save a step.
- Dialogue of episodes 1-6: keyword searches gave no genetic hits.

## Minutes per work

- tt9288892: about 12 minutes.
