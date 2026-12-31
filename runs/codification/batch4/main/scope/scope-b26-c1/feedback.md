# Feedback, scope-b26-c1

## Unclear rules
- tt2429840 (*Seed*): the `nature_nurture` row gives *Delivery Man* as a main-topic example, while the
  "Biological versus social parenthood" ruling leaves out stories only about who counts as family.
  *Seed* has nearly the same premise as *Delivery Man*. I applied the later, more specific ruling.
- The rules do not say how much of a series must ask the question for it to be a "main topic". Here one
  episode (1.2) has a subplot on it and others have jokes. I judged the series as a whole.

## Dossier
- Its "Genetic content" section argues that the series qualifies through the parenthood ruling, apparently
  without the "what makes the person" condition.
- It quotes dialogue only from 1.4. There is no enrichment file and there are no episode dossiers, so I used
  the OPUS dialogue: 1.2, 1.4 and 1.13 read in full, the other 18 available episodes searched by keyword only.
- No dialogue exists for 2.8, 2.9, 2.10, 2.12 and 2.13 (the finale), so those five were not checked.

## Procedure
- `enrich_context.py <series> --episodes` says "dialogue" without the path, and running it on an episode id
  fails ("no entry"). I found the path (`cache/opus/texts/<episode id>.txt.gz`) by file name and by
  searching the script for it.

## Minutes per work
- tt2429840: not timed.
