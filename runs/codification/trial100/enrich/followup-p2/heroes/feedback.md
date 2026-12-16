# Heroes (tt0813715) follow-up: feedback

## What was written
- 52 new episode dossiers in `works/dossiers/episodes/`, one for every episode listed "no dossier yet". With the 25 from the first pass, all 77 aired episodes have one. The existing 25 were not touched.
  - S1: E3, E5, E6, E7, E11, E14, E15, E17, E20, E22, E23.
  - S2: E3, E4, E5, E7, E8, E9, E11.
  - S3: E2, E3, E8, E10, E11, E14–E22, E24, E25.
  - S4: E1–E18 (IMDb numbering).
- Series file `works/dossiers/tt0813715.enrichment.md`, updated in these parts:
  - **Dialogue check:** the full list of mislabelled files.
  - **Dialogue wanted.**
  - **The table:** every episode dossier is listed.
  - **The "All episodes" list:** each episode now has a one-line note on its genetic content.
  - **Arc paragraphs:** additions to Chandra's list, Shanti virus, formula and Coyote Sands, and two new paragraphs: Fugitives and Redemption.
  - **People presented:** Mohinder, Chandra and Zimmerman.
  - **Quotes:** 17 more lines.
  - **Uncertainties.**
- Pages: about 73 saved, as `works/sources/<episode_id>/enrich_n.txt`. Most are Wikipedia episode articles and fandom pages, plus three Gizmodo reviews.
- Method: eight forks of this agent, with 5 to 7 episodes each. I then ran a script over all 52 dossiers. It checked that every quote of four or more words appears in the matching dialogue file or in a saved page, that the `enrich_n` labels point to files that exist, and that the eight sections are present. A few phrases built with an ellipsis splice did not match whole, and I checked them by hand. I also checked by hand the two speaker corrections and the new lines added to the series file.
- Time: about 15 minutes of wall time. The forks ran in parallel, 4 to 6 minutes each.

## Problems
- **Mislabelled dialogue files.** Nine episode files hold another episode or another work; the series file lists them all. New since the first pass:
  - S4E7 `tt1510015` holds S4E6.
  - S4E11 `tt1510004` holds S4E10.
  - S4E12 `tt1510005` holds S4E11. S4E11 is quoted from it.
  - S4E15 `tt1510008` holds S4E14.
  - S1E5 `tt0853636` holds S4E4.
  - S1E15 `tt0928267` holds S3E15.

  No file holds S1E5, S1E6, S1E14, S1E15, S4E7, S4E12, S4E15 or S4E18: those 8 dossiers rest on wiki pages only.
- **Errors in the series file, now fixed.**
  - The S1E20 line "hard coded in their DNA" was given to "a scientist". It is Mohinder: the President addresses him by name in the scene.
  - The unlabelled S3E19 line "genetics / Is an extremely complex topic" is Angela's. The Wikipedia scene and the dialogue both show it.
  - The S4E9 "device" built from Chandra's equations is a compass that tracks a physical "force", not a genetic device.
- **Recap trap.** "Previously on" openings carry lines from earlier episodes. For example, the S2E11 file opens with Bob's line on the regenerative properties of Claire's blood. The S3E8 file opens with three lines of Chandra's S1E10 self-introduction that no source places in S3E8. The forks left the recap lines out or flagged them.
- **Thin sources.** Many fandom episode pages are empty stubs, and several Wikipedia episode links redirect to the season page. S2E4 has no plot page at all: its synopsis rests on the dialogue and the season page.
- **Quote counts.** Some group-C dossiers hold 30 to 48 quoted strings, counting the synopsis and the quote list together. Many are short phrases or repeats, but they run above the brief's "about 25".

## Questions for the curator
1. **The Unaired Premiere Episode (tt1179366).** This is an unaired, longer cut of the pilot, shown at Comic-Con and released on the DVD. It has no dialogue in the corpus. It is not a compilation or recap, but it adds no new story. Recommendation: no dossier; point to S1E1, as the series file now does.
2. **Genetics as setting.** Most episodes of Volume Four and season 4 have no genetic act, only people with abilities. Under ruling 13 each now has a full dossier that says so plainly; no question unless you want them marked differently.
3. **Nature and nurture, for the coders.** Sylar's search for his biological father runs through S3E14–S3E19. In it he asks "Why I turned out the way I did", Luke wonders "if it's genetic", and Samson says "the apple didn't fall too far from the tree". These are relevant when the nature-and-nurture items are coded.
