# Feedback: enrich-b19-c1

## Titles
- tt0158772 Hades Project Zeorymer: about 4 minutes (15:52 to 15:56). One series file and four episode dossiers. All four episodes had matching dialogue, read whole.

## Unclear in the brief, or did not fit
- Episode 1 states nothing about genetics. It has a dossier only because the brief asks for the first episode of an arc.
- `enrich_context.py tt0158772` prints "dialogue: none" for the series; the dialogue shows only with `--episodes`.
- `webget.py` prints its `[cache] URL` line to stderr, so a redirected page lacks the URL the brief wants on the first line. An option to write it would help.
- `webget.py` crashes with UnicodeEncodeError on a URL with non-ASCII characters (ja.wikipedia.org); the percent-encoded URL works.
- The shell refused `sed -i` and running a helper script without approval; the URL lines were added with the Edit tool instead. `scratch/save.sh` was written and never run.

## Thin sources
- None too thin: the dialogue and the Japanese Wikipedia page on the OVA carry most of it. The Japanese page is flagged there as lacking references.
- Refused (403): TV Tropes, AnimeClick.
- The quotes were checked by eye against the dialogue, not by a script.

## For the session
- The dossier attributes to Masato a line that is Yuratei's ("If you knew I was created from Kihara's cells..."). See "Corrections to the dossier" in the enrichment file.

## Questions for the curator
none
