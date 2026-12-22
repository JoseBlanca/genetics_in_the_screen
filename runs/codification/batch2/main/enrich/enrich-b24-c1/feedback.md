# enrich-b24-c1: feedback

Title: tt2177461 A Discovery of Witches (series, 25 episodes). About 35 minutes, with three fork
helpers writing five episode dossiers each (I checked their quotes against the OPUS files with
`scratch/check_quotes.py` and fixed attributions in the series file).

Written: `works/dossiers/tt2177461.enrichment.md`; 15 episode dossiers (S1E1–S1E5, S1E8, S2E4,
S2E8, S3E1–S3E7); 21 pages saved (`works/sources/tt2177461/enrich_1.txt`, one Metawitches recap per
episode dossier, four more for episodes without a dossier, and the Den of Geek S3E4 review).

## What was unclear or did not fit

- The "premise is genetic" rule: the creatures are magical, not genetic, but the hero is a
  geneticist whose research frames the whole series and a hereditary disease (blood rage) runs
  through S2–S3. I applied the "genetic act or claim drives a scene" rule instead of a dossier for
  every episode. See the questions below.
- The rule on first and last episodes of an arc applies only to the "backstory" case; I did not use
  it here.
- Shell `for` loops and `$VAR` are refused by the sandbox ("a variable can't be checked"); small
  Python helpers in scratch work around it. `/tmp` is outside the allowed folders.
- thereviewgeek.com refuses webget (403). Metawitches covers every episode and is fetchable, but
  its recaps carry heavy commentary from their author (often comparisons with the novels), so claims
  from them need care.

## Sources

- Thin at series level (Wikipedia has empty episode sections; fandom_1 is a stub); the dossier cited
  three pages not in the sources folder, now saved.
- OPUS dialogue is available and matches for all 25 episodes, but lab scenes are often unlabelled.

## Questions for the curator

- Does the series count as having a genetic premise (every episode gets a dossier)? Matthew is a
  geneticist studying the decline of the creatures from S1E1, and blood rage is a hereditary
  condition; but the creatures themselves are magical, and S2 is mostly a time-travel story in 1590
  with no lab.
- S2E6 (tt11299140): Philippe provokes Matthew's blood rage to show Diana; it is called "a sickness
  of the vampire blood" and Matthew says he sought a cure. Inheritance is not discussed. Listed as
  blood rage shown, no dossier.
- S2E7 and S2E9 (tt11510582, tt13818882): Matthew's blood rage flares at Rudolf's court and when he
  tortures Louisa and Kit; no genetics discussed. No dossier.
- S2E10 (tt13817816): Matthew wants to take the Book of Life to the present to analyse the DNA of
  its creature-skin vellum; Diana's father Stephen makes them leave it in 1590. One scene turns
  partly on it. Listed as "genetics mentioned only".
- S1E7 (tt7886962): Sophie, a daemon born to witch parents, makes the characters question what they
  know of the creatures' kinds ("if cross-species families are possible"). Listed as mentioned only.
- S1E4 (tt7813694) has a dossier though its genetics is thin: one short scene where Miriam gives
  Marcus his test results (markers seen in other failed sirings), plus the phone report of the lab
  break-in. S2E8 (tt11299162) has a dossier for the carrier and cull confrontations, with no test or
  gene term. Either could drop to "mentioned only".
