# enrich-b26-c1: feedback

## Incident: an existing file was overwritten and then merged
All five titles already had an enrichment file in `runs/shared/run_w/dossiers/`. I first treated them as absent. My heredoc write replaced `tt0119177.enrichment.md` before I had read it. An earlier copy was in `runs/shared/run_c/dossiers/tt0119177.enrichment.md` (the run_c copies of tt0120151 and tt6292852 were byte-identical to run_w's, so it is very likely the same text, but this could not be checked for Gattaca). I merged that copy with my own additions; `run_c` was not changed. My pre-merge version is not kept separately. The other four files were completed with edits.

## Unclear in the brief
- "enrichment, to be completed" read as "to be written"; `enrich_context.py` prints the enrichment path whether or not the file exists, so it does not say that one does.
- Whether an exam given by an AI, with no profession, is `psychological` or `mind, not stated` (tt6292852: kept "mind, not stated").
- An operation on a healthy man as a disguise (Gattaca, leg lengthening): kept `medical`.
- A selection of children by upbringing, with no genes named (I Am Mother): kept `genetic`.

## Thin sources
- tt12735488: no dialogue in the corpus; web summaries and fan sites that disagree on the pregnancy threshold.

## Minutes per title
Not measured.

## Method notes
- tt0384533 and tt0120151: dialogue checked in passages chosen by search words, not reread in full for this pass.
- tt12735488: the saved pages were checked by search words, not reread in full.

## Questions for the curator
none
