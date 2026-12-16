# Dossier enrichment: brief for agents

Every title has a dossier, `works/dossiers/<id>.md`, written by a local model from the cached
sources (`code/build_dossier.py`). The coding passes need more than it gives: how each scientist is
presented, what characters say about genetics, and, for a series, each genetic story told in full.
Enrichment adds this as **new files next to the dossier**; the dossier itself is never edited. It
runs once for every title in the database, and for every new title right after its dossier is
built (`docs/HANDOFF.md`, adding titles). Decided by the curator on 2026-12-16 (`docs/rulings.md`).

## What you write

| Title | You write |
|---|---|
| film, TV film, short, episode | `works/dossiers/<id>.enrichment.md` |
| series | `works/dossiers/<id>.enrichment.md` for the series as a whole, and one **episode dossier** `works/dossiers/episodes/<episode_id>.md` for each episode with a genetic story |

Never edit `works/dossiers/<id>.md`, `works/entries/`, or any file outside the ones above and
`works/sources/<id>/` (where you save pages you fetch).

## What you read

1. `uv run code/enrich_context.py <id>` (add `--episodes` for a series): title, year, type, the
   dossier, the cached sources, the dialogue available, and a series' episodes with their IMDb ids.
   **Do not open `works/entries/`**: it holds the site's ratings, and enrichment is evidence written
   blind to them. Do not open `source_data/`.
2. The dossier, then the sources in `works/sources/<id>/` (the dossier's model may have invented
   details when the sources were thin: check every claim you take from it against a source).
3. The dialogue (below).
4. **Fetch what you need**: episode articles, episode guides, fandom and wiki pages, reviews that
   describe the characters. Only through `uv run code/webget.py URL [--max-chars N]` (cached and
   polite; never fetch pages any other way). Save each page you use as
   `works/sources/<id>/enrich_<n>.txt` (for an episode of a series: `works/sources/<episode_id>/…`)
   with its URL on the first line, and name it in your file's source list. Do not download
   subtitles: list missing dialogue under "Dialogue wanted".

### Dialogue

Dialogue is first-hand evidence, the best there is for how a character speaks and is spoken of.
Files (listed by `enrich_context.py`): `works/sources/<id>/dialogue/opus_en.txt` and
`opensubtitles_en.txt`, and `cache/opus/texts/<id>.txt.gz` (read with `zcat`; episodes of series
are under the episode's own id). When it says a title or episode is in the OPUS corpus, get its
dialogue with `uv run code/subtitle_corpus.py get <id> [<id> …]` (the OPUS OpenSubtitles corpus,
about 444,000 titles and episodes, kept locally). Search them for the characters' names and genetic terms (`gene`,
`DNA`, `clone`, `mutat`, `heredit`, `breed`, `experiment`, …) rather than reading them whole.

**Check the file first.** Subtitle files are often mislabelled (the wrong episode, a remake). Match
guest characters and plot devices of this title, not recurring characters. Record the verdict in
your file (`Dialogue check: <file>: matches | does not match | unclear`, with the names that
decided it); never quote from a file that does not match. Do not run `opensubtitles.py verify`:
the session applies the verdicts after the batch.

**Quote little.** The dossiers are not published, but dialogue is copyrighted: quote single lines
(at most two consecutive lines), each with its speaker and a cue to the scene, and paraphrase the
rest.

## Evidence rules (as in the dossiers)

- After every factual claim, the source label in square brackets: `[wikipedia_en]`,
  `[fandom_2]`, `[enrich_1]`, `[dialogue]` (with the line quoted). Sources may disagree: give both.
- Only what a source states. A critic's or reviewer's characterisation ("cold", "a mad
  scientist", "obsessed") is reported **as theirs**, with its source: "described as 'obsessed'
  by [enrich_2] (a review)". Never characterise anyone yourself.
- Nothing from memory. "Not stated in the sources" is a valid answer.

## The enrichment file (`<id>.enrichment.md`)

```
# <Title> (<year>): enrichment

Sources used: <labels with URL>. Dialogue check: <file>: <verdict> (<why>).
Dialogue wanted: <episodes or "none">.

## How each person doing genetic or scientific work is presented
## What characters say about genetics
## Corrections to the dossier
## Uncertainties
```

**How each person doing genetic or scientific work is presented.** One block per person who does
genetic or other scientific or medical work, or orders or funds it (the scientists of the story,
not every character). For each, what the sources and dialogue show of:
- manner (conventional, eccentric), warmth or coldness, practical sense or unworldliness;
- obsession or balance; state of mind (sound, disturbed); method (rigorous, intuitive);
- life outside the work (family, friends, sacrificed for the work); their attitude to their own
  work (committed, doubting, regretful) and whether it changes;
- how other characters speak of them, and how they speak of themselves and their work.
Each point with its source, as what the work shows (a scene, a line), not a verdict. Leave out a
point the sources do not show. No typology: describe, do not classify.

**What characters say about genetics.** The key lines about genetics, heredity, cloning,
engineering, eugenics, nature and nurture: who says it, to whom, in what scene, with the line.
About five to fifteen for a film; fewer when genetics is only mentioned.

**Corrections to the dossier.** Where the dossier is wrong, invents, or leaves out something
important for the genetics: the dossier's sentence, the problem, the source that shows it.

**Uncertainties.** Gaps and contradictions, sources that could not be found or fetched.

### For a series

The series file keeps the four sections above for the recurring people and lines, and adds first:

```
## The genetic stories
| Story | Kind | Episodes | Episode dossiers |
```

- **Find the episodes.** From the sources, the episode list (`enrich_context.py --episodes`),
  episode guides you fetch, and the dialogue's genetic terms, list every episode with a genetic
  story: a stand-alone genetic episode (`episode`), or a run of episodes carrying one continuing
  genetic story (`arc`, with a short label such as "Egghead"). Say how you found each.
- **One dossier per episode** with a genetic story, `works/dossiers/episodes/<episode_id>.md`, using
  the episode's IMDb id. An episode that already has its own entry and dossier (`enrich_context.py`
  shows "dossier") is not rewritten: point to it. Very many genetic episodes (more than about 25):
  write the 25 most central and list the rest in the table with "no dossier yet".
- An **arc** gets a paragraph in the series file telling the whole story across its episodes, and
  its episodes their own dossiers.

**Episode dossier**, the same sections as a dossier (`code/build_dossier.py`), followed by the
enrichment sections:

```
# <Series> "<Episode title>" (S<season>E<number>, <year>)

Series: <series id>. Sources used: … Dialogue check: …

## Synopsis                       (the whole episode in order, with the ending; 300–800 words)
## People involved with genetics or science
## Genetic elements
## Science or medicine that is not genetics
## Framing and tone
## How each person doing genetic or scientific work is presented
## What characters say about genetics
## Uncertainties
```

## Scale and order

Each agent takes a batch: about five films or episodes, or one or two series. After each batch the
session checks the files (sections present, every claim with a source label, quotes short),
applies the dialogue verdicts, and logs the batch. Order: the 100-work trial first
(`runs/codification/trial100/`), evaluated before the rest; then the works coded in full; then
the other titles in scope; then every new title as it is added.

## Final message

Under 150 words: titles done, episode dossiers written, pages fetched, dialogue checks, and what
you could not find.
