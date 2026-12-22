# enrich-b26-c1 feedback

## Titles and time
- tt9288892 Cagaster of an Insect Cage (2020, series, 12 episodes): about 10 minutes of wall time. Two forks wrote the episode dossiers in parallel (E1–E6 and E7–E12). I spot-checked their key quotes and line numbers against the OPUS files and fixed a few off-by-one or off-by-two line references in the series file.

## What in the brief was unclear or did not fit
- **The premise rule and a series whose genetics comes out halfway.** Cagaster's premise (humans turning into insects) is shown as a disease in E1–E6, with no genetic terms in the dialogue. E7 reveals that the transformation answers "latent Cagaster genes" and that the queen was made in a lab from human eggs. I applied the "premise genetic, beings on screen throughout" rule and wrote all 12 dossiers. The Cordon rule (genetics only as backstory: genetic episodes plus the arc's first and last) would give E1, E7–E12. The brief does not say which applies when the genetic nature of the premise is a mid-series reveal.
- **Labels for dialogue from another episode in a series file.** The brief gives `[dialogue: <episode_id>]`. I added line numbers (`[dialogue: <episode_id>, l.N]`), which made checking easier.
- **The sandbox and the shell.** It rejects shell loops, variables and `cd` combined with redirects, so small Python helpers in scratch were needed for grepping the dialogue and saving pages. Worth a line in the brief.

## Thin sources
- No plot synopsis of the series exists beyond TVmaze's one-line episode summaries. Wikipedia has no plot section. The fandom page has no plot.
- The Netflix title page failed with a truncated download (IncompleteRead in webget). IMDb and The Review Geek returned 403.
- The reviews (ANN, Bubbleblabber, Cinemaholic) give little on the characters. Nearly all the evidence is the OPUS dialogue, which has no speaker labels, so several attributions rest on the scene only (flagged in the files).

## Questions for the curator
- **E1–E6 (tt11628450, tt11780332, tt11780336, tt11780340, tt11780342, tt11780344): do they belong?** Each has a dossier under the premise rule, but none mentions genes. E1: Kidow takes in Ilie after a bug attack kills her father. E2–E3: the "meatball" murders in E-05, whose killer is the half-Cagaster Acht. E4: a festival and a sand bug; Qasim transforms. E5: a flashback to Kidow's adoptive father Lazarus, whom he beheaded while he was transforming. E6: a man claims Ilie, Acht ambushes them, and Ilie commands a Cagaster. If the Cordon rule should apply, keep E1 (the arc's start) and drop E2–E6.
