# enrich-b18-c1: feedback

Title: tt0218791 Sherlock Holmes in the 22nd Century (series, 26 episodes). Time: about 10 minutes
of wall clock by the system clock, with four fork helpers writing the episode dossiers in parallel
(S1E1–7, S1E8–14, S1E15–S2E3, S2E4–9), about 4 minutes each.

Written: works/dossiers/tt0218791.enrichment.md; 26 episode dossiers in works/dossiers/episodes/;
pages works/sources/tt0218791/enrich_1–7.txt. I checked the forks' quotes against the subtitle
files with a script (scratch/check_quotes.py). The quotes it could not find were titles, quotes from the
wiki and fan pages, or paraphrases with ellipses. Two fixes: in tt0922732 I removed an unsourced "beauty and the beast" framing,
and in tt0922736 I corrected a misquote.

## What in the brief was unclear or did not fit

- The premise rule ("every episode gets a dossier") versus the per-episode rule. The clone
  Moriarty is on screen in about half the episodes, spread over both seasons, and his cloned
  origin matters only in S1E3. I applied the premise rule: 26 dossiers, six of them with no genetic content. A rule for a
  recurring genetic villain who is not in every episode would help.
- Forensic DNA scans are routine in this future police show. Read literally, "a DNA test that
  settles something" makes most episodes qualify on their own (S1E10, S1E14, S1E17, S2E7, S2E9).
  I listed them as "DNA forensics only".
- The series-id OPUS file is a compilation of S1E1–3, not a single episode; the brief does not
  say how to label it. I used `[dialogue]` in the series file.
- Shell: commands with loops or variables were refused in this session, so every fetch and scan
  had to be a separate plain command or a scratch Python script.

## Sources too thin

- No episode has a detailed synopsis online except the Wikipedia summaries, and the S1E9–S2E9 summaries are one or
  two lines. The synopses rest mostly on subtitles, which have few speaker labels.
- The fan quote pages for S1E15–S1E17 and later returned 404; TV Tropes and Fanlore returned 403.

## Questions for the curator

Should these episodes keep their dossiers? They have no genetic content and no clone or Fenwick on screen:
- tt0922724 S1E6 "The Adventure of the Deranged Detective": a neurosurgeon uses nanobots to make
  Lestrade, and then Holmes, appear mad, to cover a nanotechnology theft.
- tt0922723 S1E11 "The Adventure of the Dancing Men": two scientists with a vegetable-growing
  process are attacked; a coded cartoon is the clue.
- tt0922742 S2E1 "The Secret Safe": a burglary at 10 Downing Street to copy security plans;
  Moriarty is only named.
- tt0922728 S2E2 "The Adventure of the Second Stain": a stolen holo-disc with an intelligence
  code; Moriarty is only named as the buyer.
- tt0922735 S2E4 "The Gloria Scott": a blackmail story about a prison-ship mutiny; there is one line regretting a
  missing DNA scan.
- tt0922729 S2E5 "The Adventure of the Six Napoleons": luxury cars are vandalised to find a hidden power crystal.

These have only a forensic DNA scan as their genetic content:
- tt0922743 S1E10 "The Sign of Four": unknown DNA on a remote control.
- tt0922719 S1E14 "Silver Blaze": a DNA scan confirms an alibi.
- tt0922737 S1E17 "The Man with the Twisted Lip": DNA on a coat proves that Boone is Neville.
- tt0922720 S2E7 "The Adventure of the Beryl Board": only the family's DNA is at the scene.
- tt0922718 S2E9 "A Case of Identity": DNA sweeps expose falsified reports.

These have the clone on screen but no genetic content of their own:
- tt0922731 S1E2, tt0922725 S1E4, tt0922730 S1E7, tt0922721 S1E13, tt0922734 S1E15 and tt0922739 S1E16.
