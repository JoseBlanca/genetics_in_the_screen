# enrich-b28-c1: feedback

Title: tt2758950, Helix (2014), a series. Written: the series enrichment and 24 episode dossiers (12 for each season).

## What in the brief was unclear or did not fit

- **A serial whose premise is genetic.** The test "a genetic act or claim drives at least one scene" lets in almost every episode of a series like this, so the dossiers overlap in people and setting. I left out two of the 26 episodes.
- **"At most two consecutive lines."** Subtitle lines are often half sentences. I joined two with " / ". In four places one sentence takes three subtitle lines (S1E12, S2E8, S2E12, S2E13) or is given as two neighbouring quotes.
- **Limit of about 25 quoted lines.** Where people are quoted both in "How each person…" and in "What characters say…", a few dossiers of season 2 reach 25 to 27 quotes, some of them of two or three words.
- **Speakers.** The dialogue files carry few speaker names. I named the speaker when the recap or the course of the scene settled it, and wrote "unlabelled" or named the two candidates when not.
- **The table has no place for episodes that only mention genetics.** I gave them rows of their own.

## Titles with thin sources

- The wiki has a full account only of S1E1–S1E4, S1E13 and S2E1–S2E3; for the others it has a short synopsis, and I leaned on the broadcaster's recaps, which are detailed but joking in tone, and on the dialogue.
- No recap page of the broadcaster was found for S1E1–S1E3 and S1E13.
- Reviews at tvfanatic.com for S2E9 and S2E10 gave HTTP 403.
- No wiki page was found under the names tried for Mother (the plant), TXM-7 or The 500.

## Dialogue files

- `works/sources/tt2758950/dialogue/opus_en.txt` is the double premiere (S1E1 and S1E2), filed under the series id.
- `cache/opus/texts/tt3077620.txt.gz` and `tt3199326.txt.gz` each hold the whole double premiere, in two subtitle versions. Word counts for either episode are therefore about twice what they should be.
- The other 24 files match their episodes. Some song and radio lines in season 2 have lost their spaces.

## Checks done

A script (`scratch/check.py`, `scratch/check_series.py`) compared every quotation with the dialogue or the saved page, ignoring case, spaces and punctuation, and checked sections, the length of each synopsis (403 to 473 words) and that labels are declared. Nothing is left failing. It does not check paraphrases or speakers, which rest on my reading.

## Minutes

About 20 minutes by the clock for the title (02:25 to 02:45), all episodes included.

## Questions for the curator

- **S1E5 "The White Room" (tt3217984)**: no dossier. The infected are held apart, and there is a quarrel over who emptied the transgenics laboratory; genetics is mentioned only.
- **S2E4 "Densho" (tt3735776)**: no dossier. In the future Julia kills her father, who says that a part of her will always be him and gives her a sword. That the sword bears an RNA code is told only in S2E13. Should it have a dossier for Hatake's end?
- **Borderline episodes that I included**: S1E7 "Survivor Zero" (Sutton comes for virus and cure), S1E12 "The Reaping" (Hatake defends his gift of immortality; most of the plot is a hostage story), S2E1 "San Jose" (first episode of the arc, no genetics in it) and S2E3 "Scion" (talk of grafting and Mendel).
- **Two series-long arcs**: I treated each season as one arc. TXM-7, the virus against immortals, runs through the future scenes of season 2 and could be counted as a third story. Would you rather have it apart?
- **The premiere files**: should the dialogue of S1E1 and S1E2 be split, and the series-level file be removed or renamed? I changed nothing.
