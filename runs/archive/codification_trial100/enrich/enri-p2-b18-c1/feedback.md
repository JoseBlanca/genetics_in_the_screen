# enri-p2-b18-c1 feedback: Stargate Atlantis (tt0374455)

## Time

About 35 minutes wall-clock (18:57–19:32). The 25 episode dossiers were written by four helper
agents in parallel: ATA gene, retrovirus, and two groups on Michael's hybrids and Keller's therapy.
Each worked from a common helper brief (`scratch/episode_brief.md`) and took about 5 minutes. I
did scope, fetching, dialogue checks and the series file myself. The helpers' synopses run
430–590 words and the files about 1,000–1,600 words.

## What in the brief was unclear or did not fit

- **`subtitle_corpus.py get` with many ids.** Given all 99 episode ids in one call, it extracted
  only some of them and said nothing about the rest. Run one id at a time, it extracted every one;
  only Brain Storm (tt1252205) reported "not in the corpus" at first, and a single-id call then
  extracted it too. Worth a note in the brief, or a fix in the script.
- **Episode numbering.** IMDb counts the pilot "Rising" as one episode, while Wikipedia and the
  fan wiki count it as two. Season-1 numbers therefore differ by one, and the brief does not say
  which numbering to use. I used IMDb's, from `enrich_context.py`, and said so in the series file.
- **Premise test.** Genetics recurs in every season, and the ATA gene sits in the background of
  many episodes. I still judged the premise not genetic (an expedition in another galaxy), so only
  episodes with a genetic story got a dossier. The result is exactly 25, the brief's cap.
- **Scattered mislabels.** Five episode subtitle files hold another episode, listed in the series
  file. None of those episodes is a genetic story.
- **A gene as a plot device.** Is a gene enough to make a genetic story when its only role is
  "people are hunted for their gene"? See the questions below.

## Titles whose sources were thin

None. Every episode has a long fan-wiki page and an OPUS file. Wikipedia's season pages give only
short summaries.

## Questions for the curator

1. **Travelers (S4E5, tt0958771): no dossier yet.** Larrin's Travelers kidnap Sheppard, take a
   blood sample and make him fly a derelict Ancient warship, because only someone with the Ancient
   gene can. An interface adapter "requires a small amount of necessary genetic material". This is
   the same device as "Coup D'etat", where the Genii abduct gene carriers, and that episode got a
   dossier. Should both have dossiers, or neither?
2. **Coup D'etat (S2E17) and Hot Zone (S1E12): written, but thin.** In Coup D'etat the gene is
   the motive for the kidnappings; the plot is a Genii coup. In Hot Zone the killer is a nanite
   virus, and the gene only explains why McKay survives; the line about giving everyone the
   therapy follows from that. Keep them?
3. **No Man's Land (S3E1), The Last Man (S4E20), Search and Rescue (S5E1): written as arc
   episodes.** They carry the retrovirus and hybrid arcs, but have almost no genetic dialogue of
   their own. No Man's Land uses the retrovirus gas as a weapon. The Last Man is a time-travel
   story with the hybrids as background. Search and Rescue has the hybrids only as enemies. Keep
   them?
4. **The Lost Tribe (S5E11) and Enemy at the Gate (S5E20): no dossier yet.** In The Lost Tribe,
   rogue Asgard clones speak of "irreversible genetic degradation", and Keller's therapy work goes
   on in the background. In Enemy at the Gate, Todd is found cured of the therapy. Each has a line
   or two of genetics.
