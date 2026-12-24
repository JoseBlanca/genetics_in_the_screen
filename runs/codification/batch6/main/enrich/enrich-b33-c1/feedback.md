# Feedback: enrich-b33-c1 (tt12809988, Sweet Tooth)

## Time
About 13 minutes for the one title (08:19 to 08:32), 20 episode dossiers included. One agent wrote them all; no helper agents.

## What was unclear or did not fit
- The rule for a series with a genetic premise ("a genetic act or claim drives at least one scene", plus the first and last episode of each arc) gives 20 dossiers out of 24 episodes here.
- Synopses run from about 370 to 470 words. For season 3 that is most of what the recaps hold.
- Season 3 moves the origin of the hybrids from a laboratory to a tree in a cave. The brief does not say whether a mythical origin counts as genetic; I wrote the dossiers and stated both origins.
- For episodes without dialogue the section "What characters say about genetics" holds paraphrases from recaps, marked as such.
- The shell checker refused `for` loops and `sed -i`; single commands and the edit tool worked.

## Thin sources
- Season 3 (8 episodes): not in the OPUS corpus. S3E4 has one recap only. The others rest on one to three recaps or wiki pages.
- S2E6: one recap besides the dialogue; no wiki page fetched.
- Not fetched: Netflix's Tudum explainer (incomplete read), The Review Geek (403), a TVLine interview (404), the Ready Steady Cut recaps of S3E6 and S3E7 (404), several wiki pages (empty).

## Checks
`scratch/check_quotes.py` looks for each quote in the sources labelled on its line, and checks sections, labels and headers. The flags left are nested quotation marks, episode titles, sentences quoted from the dossier, and "not stated" lines without a label. The script checks quotes, not paraphrases.

## Questions for the curator
- S1E2 (tt12809990): Dr. Bell hands Singh her records. The dialogue does not say what the treatment is made of; the wiki does. Kept as the start of the cure arc.
- S1E4 (tt12809994): the recipe from a living hybrid is heard on a recording; most of the episode is about the Animal Army. Kept.
- S2E5 (tt15137438): the false cure is presented to the warlords, who are offered places in a walled estate. Kept because hybrid stem cells drive the scenes.
- S2E6 (tt15137434): the escape from the zoo; Singh goes back for his research and "the right DNA". Kept as the end of the cure arc.
- S3E1 (tt27665470): the journey north begins; the genetics is Zhang's insistence that the baby will be human. Kept as the start of the third arc.
- S3E5 (tt27665492): the siege of the outpost; Zhang explains that Gus's blood would end hybrid births. Kept.
- S1E3, S1E5, S2E8 and S3E4 have no dossier. S1E3 (tt12809992) is the closest call: Gus and Jepperd go to a market, while Singh says he cannot follow Bell's method because hybrids are "half human and children".
