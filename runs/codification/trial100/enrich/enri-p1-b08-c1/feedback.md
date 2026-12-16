# enri-p1-b08-c1 feedback

Title: tt13634792 Mouse (2021, series, 20 episodes + 2 recap items). About 55 minutes wall clock: about 20 for context, dialogue checks, source search and the series file; the 20 episode dossiers were written by four forks of this agent (5 episodes each) in parallel, about 5-6 minutes each of wall time.

Output: works/dossiers/tt13634792.enrichment.md; 20 episode dossiers in works/dossiers/episodes/ (tt13938458 … tt13938522); sources saved as works/sources/tt13634792/enrich_1-3.txt (TVmaze guide, JazmineMedia ep20 recap, KDramaWorlds guide). Note: the saved enrich files lost the page's first text line (the title line) because of how I piped webget's output; the URL is on line 1 as required.

## What was unclear or did not fit

- A serial (one continuous story) fits the "arc" rule, which made every episode an arc episode: 20 dossiers, several of them (4, 5, 7, 8, 12, 14, 16) with genetics only as the premise. The brief says so explicitly, so I followed it, but for serials the cost/benefit is poor; a rule such as "for a serial, dossiers only for episodes with explicit genetic content, the rest summarised in the arc paragraph" would save work.
- The episode-dossier format has no "Corrections" section, so where an episode dossier contradicts the series dossier the point lives only in the series file.
- Labels for dialogue of another episode inside an episode dossier (`[dialogue: <other_id>]`) are not defined in the brief; the forks used that form.
- The OPUS file under the series id was a recap special; the brief does not say what to do with the series-level file. I gave it a verdict and did not quote it, except that one fork used its clips captioned as episode 1 scenes.

## Sources too thin

- No per-episode recap could be read (Dramabeans, TheReviewGeek, MyDramaList: 403; IMDb, AsianWiki, simkl, SCMP: empty). The dossiers rest on subtitles without speaker labels, so many attributions are inferred and marked.
- Episode 1 (tt13938458): its cached dialogue is the Theatrical Cut (mismatch); its dossier is thin on the present-day plot and its ending. Dialogue wanted.
- KDramaWorlds (enrich_3), which the original dossier relied on, looks unreliable (generic recaps, wrong airdates); flagged everywhere it is used.

## Dialogue verdicts (for the session to apply)

- tt13938458 (episode 1): does not match (file is "Mouse: Theatrical Cut").
- tt13634792 (series-level file): does not match the series; it is a recap special.
- tt13938462 … tt13938522 (episodes 2-20): match.
- tt15122350 (Theatrical Cut): matches. tt14459190 (Special): matches a special.

## Questions for the curator

- tt15122350 "Mouse: The Theatrical Cut" (listed by IMDb as episode 1.22): a re-edited compilation of the whole series (its opening reproduces the 1995 dinner where Daniel Lee presents the psychopath-gene test). Same story, no new genetics as far as checked; I gave it no dossier. Should compilations get one?
- tt14459190 "Special" (1.21): behind-the-scenes, actor interviews and recap clips; no dossier. Recommend excluding.
- Episodes 4, 5, 7, 8, 12, 14, 16 have dossiers although genetics appears in them only as the premise (talk of "monsters", forensic DNA, a caption "Is murder hereditary?"). Kept per the brief; tell me if they should be dropped from the table.
