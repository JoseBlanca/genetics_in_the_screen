# Feedback, scope-b20-c2

## Unclear rules
- tt0155425: "present throughout" against "one season or one villain" (Relevance) does not cover a one-season series whose geneticist recurs in about a third of the episodes. I chose `relevant`.
- tt0155425: the rules do not say whether "regeneration" or "reanimation" of the dead counts as genetics when only later episodes call the same process cloning (S1E6 against S1E10 and S1E13).
- tt0155425: a storyline whose device is genetic in name only (S1E8, "chrono-genetic-velocirator") is not covered. I chose `mention`.

## Dossier
Enough to decide the scope, but it misses storylines that the dialogue shows:
- S1E13 (tt0526650): Inferno is explicitly cloned, from ashes sold by a mortician. The dossier says the framing is not stated.
- S1E21-22 (tt0526664, tt0526665): the Phoenix Institute is called a "genetics lab", and Darcy's father is cloned from a two-year-old hair. Not in the dossier.
- S1E2 (tt0526663): Hurricane's change is called a "mutation of our DNA". The dossier says it is not genetic.

## Procedure
- `code/enrich_context.py --episodes` says which episodes have dialogue but gives no file paths, and answers "no entry" for these episode ids. I looked in the script's text for the paths and found the files by id in `cache/opus/texts/`.
- I also searched the two cached Wikipedia pages in `works/sources/tt0155425/`, which the script lists as sources.
- I searched all 22 episodes for genetic terms and read only passages around the hits, not whole episodes.

## Time
- tt0155425: a few minutes (not timed exactly).
