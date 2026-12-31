# Feedback: enrich-b24-c1

Title: tt0429416, Project ARMS (series, 53 episodes listed by IMDb). About 7 minutes in all, by the clock.

## What in the brief was unclear or did not fit
- The brief asks for 300–800 words of synopsis per episode. For season 2 the only sources are paragraphs of about 150–200 words, so those synopses are shorter; each file says so.
- "The first and last episode of each arc get one too": where an arc starts is a judgement when a premise is genetic from the outset. I started each arc at the first episode with an explicit genetic claim, not at S1E1.
- Several arcs share episodes (S1E26, S2E17), so the arc table repeats dossiers.
- The series dossier's sources were not cached (`works/sources/tt0429416/` did not exist); I created the folder.
- Franchise wikis: the two fandom pages mix the manga and the anime without episode references. They are saved as enrich_4 and enrich_5, but no claim rests on them. They hold details worth checking against season 2's dialogue if it is ever found (Keith White's genetic material as the base of the clones; gene "boosting" of the Hounds; drugs given to the Chapel Children in the womb).

## Sources too thin
- Season 2 (S2E1–S2E27): no dialogue in OPUS; only Wikipedia's and TheTVDB's summaries. The nine season 2 dossiers have no quoted lines.
- S2E27, "Epilogue of ARMS": nothing found.

## Checks
- All 26 season 1 dialogue files match; they are listed one by one in the series file. The ones without a dossier were checked by searching for names and devices, not read whole.
- `scratch/verify.py` compares every quotation in the files with the sources and dialogue.
- Speakers are inferred from the scene, since the files have no labels; doubtful ones are marked "unlabelled".

## Questions for the curator
- S1E13 "Blue Men" (tt1169862): no dossier. The teens reproach the Blue Men with having been born in the laboratory to be implanted, and the founder answers that ARMS are "the key" to mankind's evolution. The quarrel drives a scene, but no gene is mentioned. Does it count?
- S2E8 "Canary" (tt3099788): no dossier. Silver, a clone, remembers being told that the Keith Series have no free will, and his canary dying of an ARMS implant. It bears on clones, but the summary makes no genetic claim.
- S2E20 "Fortress" (tt3099748) and S2E22 "Human" (tt3099982): dossiers written because Wikipedia calls the Next "cyborg clones". They may be copies of a mind in machine bodies, and then not genetic. In S2E22 the leader of the Next dies and his maker apologises.
- S2E26 "Life" (tt3099930): dossier written only as the end of the Keith Series arc; its last scene shows two of the clones as children, with no genetic act.
- S1E25 "Judgement" (tt1169873): dossier written because the engineered bodies of the Red Caps age and die; genes are not mentioned in its dialogue.
