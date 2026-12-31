# enrich-b12-c1: feedback

## Problems found
- tt1877832: the stored dialogue (`works/sources/tt1877832/dialogue/opus_en.txt`, and `cache/opus/texts/tt1877832.txt.gz`) is a director's commentary, not the film. `subtitle_corpus.py get` takes the largest corpus member, which favours commentary tracks. I used member `OpenSubtitles/raw/en/2014/1877832/1957938040.xml`, copied to `scratch/tt1877832_1957938040.xml.txt`. The stored file should be replaced (session); other films may have the same problem.
- The brief asks for a dialogue file from `subtitle_corpus.py`; it has no way to pick another member, so I read the zip with a small script (`scratch/members.py`).
- Thin sources: tt3127794 (short Wikipedia, unlabelled subtitle). Fandom pages for Gintama gave no text (not saved).
- The dossier of tt2790012 had a Wikipedia source only in the season list; the fandom page was added (`works/sources/tt2790012/enrich_1.txt`).

## Minutes per title (rough, not timed)
- Cloud Atlas 4, X-Men 4, Gintama 2, Bones 2, Anselmi 3.

## Questions for the curator
none
