# followup-p2 feedback: Black Lightning (tt6045840), the remaining 33 episodes

## What I wrote
- 33 new episode dossiers in `works/dossiers/episodes/`, so all 58 episodes now have one:
  - S1: tt6923412, tt7449256, tt7550466, tt7567234, tt7596844, tt7626576, tt7641764, tt7641772
  - S2: tt8421198, tt8421202, tt8421204, tt8421206, tt8421208, tt8421212, tt8421216, tt8421218, tt9252766, tt9252768
  - S3: tt10706906, tt11030558, tt11280928, tt11328172, tt11504102, tt11617530, tt11681620
  - S4: tt11568522, tt13504380, tt13504382, tt13504386, tt13504388, tt12618520, tt13504394, tt13504404
- 33 pages fetched: one arrow.fandom.com episode page each, saved as `works/sources/<episode_id>/enrich_1.txt`.
- Series file `works/dossiers/tt6045840.enrichment.md` updated:
  - the header and dialogue check now cover all 58 episodes;
  - the table was rebuilt: every episode has a dossier, the arcs are extended, and there is a new row for the convict-meta and Markovia sub-thread (S2E10, S2E12–S2E15);
  - lines added to the arc paragraphs, the quotes and Lynn's and Jace's blocks;
  - two uncertainties added (the S2E6 twins; the S4E3 speaker).
- The series has no compilations, recaps or specials.

## Time
About 30 minutes. Four forks wrote 8, 10, 7 and 8 episodes, about 6 minutes each. I then checked their work and edited the series file.

## Checks
- I scripted a check of every new dossier: all 8 sections are present and the synopses run 310–590 words.
- Every quoted string in a line labelled [dialogue] was searched in the subtitle file.
  - Every string the search did not find was either a phrase from Wikipedia or the fan wiki, labelled as such and verified in that source, or prose caught between two quotes.
  - Fixed one wrong label: S1E1 cited "the meta-gene" to the season 1 Wikipedia page, which does not have it.
- I verified every new quote in the series file against the subtitles.
- I compared all 58 subtitle files with each other for duplicates. The only one is S3E6 (tt11030558), which holds S3E8.
  - The forks checked each file against its episode's guest characters and devices: 57 match, and S3E6 does not.
  - Many files open with a "previously on" recap; the dossiers mark recap lines.
- `validate.py`: all files valid.

## Problems
- **S3E6 has no dialogue of its own** (verdict to apply: `tt11030558: does not match`). Its dossier comes from the summaries alone and lists the dialogue as wanted.
- **Fan-wiki pages are filed inconsistently.**
  - Some season 3 pages exist only under the short title, e.g. `The_Book_of_Markovia:_Chapter_Four`.
  - S2E9 is at `..._Gift_of_Magi`.
  - Painkiller is at `Painkiller_(Black_Lightning)`.
- **Small source disagreements, noted in the dossiers:**
  - Lydell Green (Wikipedia, S4E2) against Lydell Jackson (S4E5 dialogue).
  - Odell dies in S3E6 according to the fan wiki, but is wounded according to Wikipedia and the S3E7 page.
  - The S1E6 break-in is at the hospital in Wikipedia, at Lynn's lab in the dialogue.
- **Speaker labels are few,** so many quotes are given a speaker by the scene or marked "unlabelled".

## Questions for the curator
1. **S2E6 and S2E7 (the Sange and the Perdi).** Looker's silver "element" passes from a white father to his unborn twins ("it's in the babies, too"). The twins of a Black mother are born one Black and one white, and the sources do not explain how. I treated this as setting, not as a genetic story. Should it count as an inheritance claim?
