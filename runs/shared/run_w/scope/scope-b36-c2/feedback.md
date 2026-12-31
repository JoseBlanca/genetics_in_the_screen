# Feedback: scope-b36-c2

## Rules that were unclear

- **Cloning passed off as IVF** (tt3830828). "Cloning: `genetic` only, never `reproductive`" pulls against "a technique only claimed counts when the plot turns on it". The women believe that they have IVF with donor sperm, and the clinic is also said to give real IVF. I listed `reproductive`, `relevant`.
- **Research on psychiatric diagnosis** (tt37923446, Rabari's fMRI). "Never also `medical_research` for the same act" does not say what to do with research on a psychiatric method, apart from one patient's treatment. I kept `psychiatric` only; the enrichment file lists `medical_research`.
- **Lines about heredity with no act** (tt5396394). §3 says that a field with no act is not listed, while §4.3 calls a passing reference to genetics a `mention`. I followed §4.3. In tt4635276 the only line ("She passed it down") is not in genetic terms, so I listed nothing.
- **An operation that prepares an IVF** (tt4635276, the polyps). The sheet names only taking out eggs or sperm as a step of the IVF. I listed `medical`, `mention`.
- **One case among several in an episode** (tt37923446). It is not clear whether a field that creates the main case, but not the others, is `central` or `relevant`. I chose `relevant`.

## Evidence

- `enrich_context.py` listed no dialogue file that I could search. I ran it for tt3830828, tt4635276 and tt5396394; for tt5396394 it says to get the dialogue from the corpus, which I did not do because the prompt forbids downloading. I did not get its listing for tt38644602 and tt37923446, whose dossiers say that there is no dialogue.
- The dossiers of tt3830828, tt4635276 and tt5396394 cite episode dialogue in `cache/opus/texts/`. The command does not list those files, so I did not open them. No quote was checked against dialogue: all are as the dossier or the enrichment file gives them.
- No dossier was too thin to decide. The thinnest points are the aim and result of the K1 study (tt38644602), and tt37923446, which is known only from recaps and a review.

## Minutes per work

The five were read and decided together, in about 3 minutes in all: under 1 minute per work.
