# Feedback: follow-up on Riverdale (tt5420376), rulings 13–15

## What I wrote

New episode dossiers in `works/dossiers/episodes/`:
- tt7124300 S2E15 "There Will Be Blood": the Blossom-blood will, Chic's refusal, Betty's secret floss sample.
- tt7124328 S2E16 "Primary Colors": the result ("no Blossom DNA"), Alice says Hal is not Chic's father.
- tt10884082 S4E4 "Halloween": Nana Rose's absorbed-triplet story (Julian) and the doll.
- tt11286746 S4E8 "In Treatment": Mrs. Burble's chimerism test, negative; Betty on "the serial killer genes".
- tt15327926 S5E17 "Dance of Death" (**new, found in the search**): DNA identifies a victim, and Betty's DNA matches the trucker-killer as a distant cousin, leading to the hidden Starkweather Blossoms.
- tt20222282 S6E16 "Blue Collar" (**new**): Kevin steals Baby Anthony's pacifier for a paternity test; Toni takes it back; Percival names Fangs the father. The same episode has Betty and the dying Charles on the "darkness" (part of the gene arc between S6E15 and S6E20).

Series file `works/dossiers/tt5420376.enrichment.md`: table rebuilt (two new arcs, two new episodes, S4E6 and S1E9/S1E12 as "genetics mentioned only"); how-found paragraph updated; one sentence on S6E16 added to the gene-arc paragraph; new paragraphs for Chic's test, Julian, and the other DNA tests; Dr. Curdle Jr. and Dr. Patel extended, Mrs. Burble, Betty (ordering tests) and Kevin added; eight quote lines added; a correction (the dossier leaves out all these tests); the uncertainty about the doubtful threads updated. Existing episode dossiers not touched.

Pages fetched (fan wiki episode pages, saved as `works/sources/<episode_id>/enrich_1.txt`): the six episodes above and S4E6 (tt11056146).

Dialogue checks: all seven files match their episode (deciding names in each dossier). S2E15 and S2E16 both carry the floss scene, once as the end of S2E15 and once as the cold open of S2E16; they are different episodes, not a misfiling.

## Minutes

About 35.

## Problems

- Misfiled subtitles noticed in passing, not used: `tt5728936` (S1E10) carries S1E6's line "Like on a cellular DNA kind of level?" and its "twincest" line, so it looks like a second copy of S1E6; `tt8590030` (S3E19) opens with the same "previously on" as S3E18 and shares the line "But the twins are innocent." Worth a check when those episodes are used. The files I used all match.
- `subtitle_corpus.py get` was not needed: the previous agent had already fetched all 137 episode files into `cache/opus/texts/`.
- The fan wiki's S4E4 plot calls the triplet "Julius" once; the dialogue says Julian.

## Questions for the curator

1. **S4E4 "Halloween" (tt10884082).** Nana Rose tells Cheryl, at a seance, that she "absorbed" a third triplet in the womb, Julian, and the haunting by his doll fills the Blossom scenes. There is no test or genetic term in this episode; the DNA (chimerism) test comes in S4E8. I wrote the dossier as you asked; is an absorbed-twin story by itself genetic, or is S4E4 only the set-up of S4E8?
2. **S4E6 "Hereditary" (tt11056146).** The doll haunting continues (Cheryl drowns the doll); Uncle Bedford, finding Jason's corpse, says "A certain sickness in our bloodline." I listed it as "genetics mentioned only". Recommendation: keep it so.
3. **S5E17 and S6E16 are new.** S5E17: a forensic DNA match that turns into a kinship finding (the killer is "your very distant cousin", a hidden Blossom line) and drives the rest of the episode. S6E16: a paternity test is requested, a sample stolen, and the paternity answered by a sorcerer. I gave both dossiers under ruling 15 (a DNA test that settles something / a genetic act drives a scene). Recommendation: keep both; S6E16 also carries the gene arc (Betty and Charles on whether the "darkness" was there from childhood).
4. **Forensic DNA in general.** S4E14 has a single line about being framed with "my DNA smeared all over everything". I left it out as forensic evidence, not genetics. A rule for forensic DNA would help other crime series: recommendation, forensic identification alone is not a genetic story, but a match that reveals kinship is.
