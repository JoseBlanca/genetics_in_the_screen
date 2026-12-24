# Feedback, scope-b29-c2

## Rules that were unclear
- **Eugenics, sterilisation for population control** (tt2384811, episodes 1.5 and 2.1). The rule lists
  "forced sterilisation" as eugenics, under "improving a people's or a line's heredity". It does not
  say whether mass sterilisation with random survivors, aimed only at numbers, counts. Here it did not
  decide the group, because Carvel does select by descent (2.1, 2.4, 2.5).
- **Forensics, planted DNA** (tt2384811, episode 1.1). The rule separates "a plot point" from "a passing
  DNA test", but gives no guide for a short scene that has consequences, nor for one episode of a series.

## Dossier
- Too thin, and misleading, on the genetics; the scope was decided from the dialogue.
  - It gives the plan as a cure sold to certain genetic profiles and races. That is the group's guess in
    1.4; 1.5 corrects it: Janus sterilises 90 to 95% of people.
  - It leaves open whether Deel's syndrome is genetic. The dialogue says it is hereditary (1.1) and
    engineered by the Network (1.5).
  - It does not mention the Roma adjustment (2.5) or call Carvel a geneticist (1.2).
- There is no enrichment file and there are no episode dossiers.
- The series' own `dialogue/opus_en.txt` appears to be the text of episode 1.1. The episodes' dialogue is
  in `cache/opus/texts/<episode id>.txt.gz`, but `enrich_context.py --episodes` prints only "dialogue",
  not the path; I took it from a search of `code/enrich_context.py` and a file listing.

## How the dialogue was read
- All twelve episodes were searched for genetic terms and the main hits read in context; no episode was
  read in full.

## Minutes per work
- tt2384811: not timed.
