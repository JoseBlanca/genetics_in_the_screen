# Feedback: enrich-b19-c1 (tt0101029, Age Unknown)

Time: about 6 minutes for the title (series file and three episode dossiers).

## The brief

- **One dialogue file for a whole series.** The OPUS file is filed under the series id and holds all three episodes (breaks at lines 386 and 710, where the recaps start). The brief does not foresee this. I cite it as `[series dialogue]` in the episode dossiers and `[dialogue: episode N]` in the series file.
- **Last episode of an arc.** Episode 3 names no gene; it has a dossier only because the first and last episodes of an arc get one.
- **PDF sources.** `webget.py` gives raw bytes for a PDF, and no PDF reader is installed. I decoded the thesis with a helper script (`scratch/pdf_text.py`).
- **Saving pages.** Shell redirects into `works/sources/` were not permitted, so I wrote the four `enrich_*.txt` files by hand from the fetched text, leaving out navigation. The thesis file holds only the section on this series. They are not byte copies; the full pages are in the webget cache.

## Thin sources

- No synopsis per episode exists in what I found: the episode synopses rest on unlabelled fan subtitles. The treatment scenes of episode 3 cannot be settled without the picture (what the actor is given, who falls ill, who survives).
- Svensk Filmdatabas refused (403). The 1991 reviews are known only through the thesis.

## Point for the coders

- The dossier says that PMA is tried on the actor. The dialogue points rather to an overdose of GDF. See "Corrections to the dossier" in the enrichment file.

## Questions for the curator

none
