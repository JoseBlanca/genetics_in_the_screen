# Feedback, scope-b28-c1

## Unclear rules
- tt12327578 (Star Trek: Strange New Worlds), `nature_nurture`: the rule asks for a "main topic of
  the story". For a series, it is unclear whether an explicit but secondary thread in one character's
  arc qualifies (S2E2: "Genetics is not destiny ... You were not born a monster", about La'An's
  descent from Khan). I left it out; a per-storyline reading would put it in, on the nurture side.
- tt12327578, `eugenics`: "Eugenic aims pursued with genetic technology are both groups" does not
  say whether the Eugenics Wars as backstory, plus one episode set in the lab that makes Khan (S2E3),
  is enough of a plot element. I included it. Also unclear whether a culture that genetically
  modifies its own unborn children (Illyrians) is eugenics; I treated it as genetics only.

## Procedure
- `code/enrich_context.py --episodes` marks which episodes have dialogue but does not print the
  paths; I found them in `cache/opus/texts/<id>.txt.gz` and `works/sources/<id>/dialogue/opus_en.txt`
  (S1E3, S2E2). Printing the paths with `--episodes` would save time.

## Thin dossiers
- tt12327578: the dossier covers seasons 1-2 only; S3-S5 have no dialogue and no dossier. The
  dossier also omits S2E5 "Charades" (Spock made human by a genetic alteration), found only in the
  dialogue.

## Minutes per work
- tt12327578: about 15 minutes.
