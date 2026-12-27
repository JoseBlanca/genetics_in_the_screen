# Feedback, facts-d01-c2

## (a) Rules that were unclear
- **Research subject, `practice_status`** (tt0046729, action 5: "Five months of tests on Blix to learn how he survived"). "Judge the technique" gives `established` (examinations), although the person studied has no precedent. Does an unheard-of subject count?
- **`clinician` for a physicist who treats** (tt0046729: Rodell "Says he is not a doctor of medicine"). The key "treats or tests patients" gives `clinician`, and `profession` then only fits `other`.
- **Collective guilt told by one character** (tt0075763: "Homer concludes that Hancock, Roades and Grimes keep the owners ill"). The sheet does not say whether a character's conclusion, never confirmed for one of those named, is enough to make that person an agent.
- **Consent of a delirious patient who asked for the treatment before** (tt0079339, action 15: "although Meg, delirious, begs her not to cut").
- **"Grown faster" or a genetic change** (tt0092677, action 6: "genetic growth promoter"). §4.1 excludes drugs and being grown faster from `altered`; A2 and §5.4 pull the other way when the substance is presented as genetic.
- **The remedy found by chance** (tt0092677, action 13: Marwella "has been drinking with her friend Dede, has recovered"). An act that heals without any medical aim: coded `care`, field `none`, purpose `bond`.

## (b) Values needed that the lists did not have
- `trait`: size or growth (tt0092677; `appearance` used).
- `social_axis`: place, city against country or mountain (tt0079339; `none` used).
- `technique_care`: bleeding, and other traditional remedies (tt0079339; `other` used).

No `proposals` entries were written for these in the JSON files.

## (c) Where the sheet did not decide, ranked
1. tt0075763, action 2: whether Doc Roades is an agent of the harm or an unknowing prescriber. Action 3 (`conceal`) follows from the same choice.
2. tt0092677, action 6: `modify` and `altered`, or an ordinary drug.
3. tt0079339, action 15: `overridden` or `agreed`.
4. tt0081254, action 1: whether Gaston's blows are a cause of the illness, and so on the thread.
5. tt0081254, action 7: whether the Baron is the one who treats the teeth; the dossier's synopsis says so, the enrichment calls it uncertain.
6. tt0079339, context: `access` `unequal` or `universal`.

## (d) Units too thin to code
None: no work is coded in units.

## (e) Minutes per work
From the clock, reading of the work included; the sheet, format and examples are not.

| Work | Minutes |
|---|---|
| tt0046729 | about 2 |
| tt0075763 | about 1 |
| tt0079339 | about 1.5 |
| tt0081254 | about 1 |
| tt0092677 | about 2 |

## Validator
5 files, 0 errors. One warning left in place: tt0092677, action 11, `practice_status` with agent `not_stated`. The line is spoken by an unnamed person, who is a human agent by §5.5, so the value `not_stated` was kept.
