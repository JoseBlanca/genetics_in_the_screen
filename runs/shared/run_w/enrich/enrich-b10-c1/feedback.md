# Feedback: enrich-b10-c1

## Unclear in the brief, or did not fit

- The three titles are stories of a series, and the context command still gives them as type "film". The task file settles it.
- *Juana's Story* is a daily serial of 65 chapters. "As for a film" works for the synopsis, but the staff of the clinic have one or two sentences each in the chapter summaries, so most points of the block per person are "not stated".
- *The Lottery*: the story of the embryos and that of the infertility virus meet all the time (the donors, the vaccine, the President). I told the virus only where it touches the embryos, and gave genetic and medical research rows for those points. Another agent could draw the line elsewhere.
- *The Lottery*: the OPUS file under the series' id (`tt3314228.txt.gz`) is the dialogue of S1E4 only.
- *Double Parked*: the second season has no dialogue in the corpus. TVmaze and TheTVDB give different air dates.

## How the files were made

- For *Juana's Story* and *The Lottery* the older files in `runs/shared/run_c/dossiers/` were read first and used as a start, so these files are not independent of them.
- For *Juana's Story* and *The Lottery*, every string in double quotes was looked up by script in the subtitles and saved sources, and all were found (`scratch/check_quotes.py`). It checks the words, not the speaker. This was not done for *Double Parked*.
- Some paraphrases were checked again in the subtitles after writing, and a few were corrected; not all of them were.

## Too thin

- *Juana's Story* (tt31511583): no dialogue; the practitioners are hardly described. The plot itself is well covered.

## Minutes per title

Not timed title by title. The work began at 22:39; the last files were first written by 22:43, and checks followed.

## Questions for the curator

None.
