# Feedback, scope-b28-c1

## Rules that were unclear
- **Eugenics, an elite that kills everyone else to repopulate the world** (Z Nation, Zona's Reset, S4E1 and S4E11-13). The rule covers "culling" and "controlling who is born or who survives", but does not say whether the survivors must be chosen for a heritable trait. Here they are a rich, vaccinated group, and the hereditary aim is one line (S4E12: "repopulate it with their genetically modified offspring"). I chose eugenics.
- **Conversion into a new race** (Z Nation, Murphy's Blends, season 3): people are turned by bite or vaccine, not bred. The rule does not mention it. I chose genetics only.
- **Ordinary medicine or genetics**: a cure from a hybrid's blood is told mostly as antibodies and vaccines, with few gene words. I relied on the rules for lab pathogens and for a genetic being present throughout a series.

## Dossier
- Not too thin to decide genetics, but it misses points that only the dialogue gives: Merch as a "genetic recombiner" (S1E12), the plan to sequence Murphy's genes (S1E13), the genetically modified fungus (S3E1), and the whole Reset plot with the "genetically modified offspring" (season 4), without which eugenics would not have been seen.
- There are no episode dossiers and no enrichment file.

## Method
- `enrich_context.py --episodes` says "dialogue" for each episode but gives no path. The 68 files were found in `cache/opus/texts/<episode id>.txt.gz`. All were searched for genetic terms; only passages around the hits were read, not whole episodes.
- The episode lists of the storylines hold the episodes where the element was found in the dialogue or placed by the Wikipedia summaries. They are not complete, above all for Murphy, who is in every season.
- The Bash call to extract the rubric section with `awk` was refused; the section was read with the Read tool instead (lines 21-59, that section only).

## Minutes per work
- tt3843168: about 3 minutes.
