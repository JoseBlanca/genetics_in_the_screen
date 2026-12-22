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
   blind to them. Do not open `works/codings/` (the codings) or `source_data/`.
2. The dossier, then the sources in `works/sources/<id>/` (the dossier's model may have invented
   details when the sources were thin: check every claim you take from it against a source).
3. The dialogue (below).
4. **Fetch what you need**: episode articles, episode guides, fandom and wiki pages, reviews that
   describe the characters. Find pages with WebSearch (to search only); read every page through
   `uv run code/webget.py URL [--max-chars N]` (cached and polite; never fetch pages any other way;
   fandom `/wiki/` links work through it). Some sites refuse automated reading (403): move on to
   another source. Save each page you use as
   `works/sources/<id>/enrich_<n>.txt` (for an episode of a series: `works/sources/<episode_id>/…`)
   with its URL on the first line, and name it in your file's source list. Do not download
   subtitles: list missing dialogue under "Dialogue wanted".

### Dialogue

Dialogue is first-hand evidence, the best there is for how a character speaks and is spoken of.
Files (listed by `enrich_context.py`): `works/sources/<id>/dialogue/opus_en.txt` and
`opensubtitles_en.txt`, and `cache/opus/texts/<id>.txt.gz` (read with `gzcat`; plain `zcat` fails on macOS; episodes of series
are under the episode's own id). When it says a title or episode is in the OPUS corpus, get its
dialogue with `uv run code/subtitle_corpus.py get <id> [<id> …]` (the OPUS OpenSubtitles corpus,
about 444,000 titles and episodes, kept locally). Search them for the characters' names and genetic terms (`gene`,
`DNA`, `clone`, `mutat`, `heredit`, `breed`, `experiment`, …) rather than reading them whole.

**Check the file first.** Subtitle files are often mislabelled (the wrong episode, a remake). Match
guest characters and plot devices of this title, not recurring characters. Record the verdict in
your file (`Dialogue check: <file>: matches | does not match | unclear`, with the names that
decided it); never quote from a file that does not match. A file filed under another
episode's id whose content matches this episode may be quoted: name it in the check line
(`Dialogue check: <file> (filed under <other id>): matches`). Do not run `opensubtitles.py verify`:
the session applies the verdicts after the batch.

**Quote little.** The dossiers are not published, but dialogue is copyrighted: quote single lines
(at most two consecutive lines), each with its speaker and a cue to the scene, and paraphrase the
rest; about 25 quoted lines per film or episode in all. Subtitle files often lack speaker labels:
name the speaker when the scene makes it certain, otherwise write "unlabelled" and the scene.
A fan wiki's "Notable quotes" section gives speakers and can settle an attribution.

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
These are what to look for, not values to assign: write what a scene, a line or a sourced
description shows ("he shouts at the farmer for water before filming [dialogue]"; "described as
'disturbed' [wikipedia_en] (cast list)"), never your own adjective. Leave out a point the sources do
not show. No typology: describe, do not classify.

**What characters say about genetics.** The key lines about genetics, heredity, cloning,
engineering, eugenics, nature and nurture: who says it, to whom, in what scene, with the line.
About five to fifteen for a film; fewer when genetics is only mentioned.

**Corrections to the dossier.** Where the dossier is wrong, invents, cites the wrong source, or
leaves out something important for the genetics (such as characters disputing what was done: one
says the creatures were found in nature, another that they were made in a lab): the dossier's
sentence, the problem, the source that shows it.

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
  Include episodes the dossier missed. When the series' premise is genetic (clones, engineered
  people or pathogens, powers from genes, a genetic condition the story turns on), an episode gets a
  dossier when a genetic act or claim drives at least one scene in it, and the first and last episode
  of each arc get one too, so that a storyline's start and end can be seen; genetic beings merely
  present on screen (cloned animals in a chase, a mutant in a fight) do not make a genetic scene
  (curator, 2026-12-21, after batch 2's series: Cordon had 20 dossiers with 4 genetic, Chaos Theory 21
  with none). A daily telenovela is coded from its series file alone, with no chapter dossiers; the
  series file then gives each arc with the chapters where it begins, turns and ends (curator,
  2026-12-21, after Os Mutantes: 239 chapters). In other series an episode gets a
  dossier when a genetic act or claim drives at least one scene (a DNA test that settles something,
  a breeding plan carried out, an engineered being made or studied); an episode with only a line
  about genetics is listed in the table as "genetics mentioned only".
  Compilations, recaps, clip shows and behind-the-scenes specials get no dossier: list them in the
  table as such. When you doubt whether an episode belongs, write it under
  "Questions for the curator" in your feedback file with a line on its plot, and go on.
- **One dossier per episode** with a genetic story, `works/dossiers/episodes/<episode_id>.md`, using
  the episode's IMDb id. An episode that already has its own entry and dossier (`enrich_context.py`
  shows "dossier") is not rewritten: point to it. There is no cap: write every dossier the rules call
  for. For a long series, split the episodes among helper agents (forks), five to ten each, and
  check their quotes and labels yourself.
- **Screen only.** Franchise wikis mix in novels, comics and games: use a claim only when the page
  ties it to an episode of this series.
- **Labels across folders.** An episode's own sources are in `works/sources/<episode_id>/`, the
  series' in `works/sources/<series_id>/`, and the labels collide. In an episode dossier write
  `[series enrich_5]` for a series source; in the series file write `[<episode_id> enrich_1]` and
  `[dialogue: <episode_id>]`; plain labels mean the file's own folder.
- An **arc** gets a paragraph in the series file telling the whole story across its episodes, and
  its episodes their own dossiers.

**Episode dossier**, the same sections as a dossier (`code/build_dossier.py`), followed by the
enrichment sections:

```
# <Series> "<Episode title>" (S<season>E<number>, <year>)

Series: <series id>. Sources used: … Dialogue check: … Dialogue wanted: …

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

Each agent takes a batch: about five films or episodes, or one series (an Opus agent; SG-1, 213 episodes and 25 episode
dossiers, took one agent about 16 minutes). After each batch the
session checks the files (sections present, every claim with a source label, quotes short),
applies the dialogue verdicts, and logs the batch. Order: the 100-work trial first
(`runs/codification/trial100/`), evaluated before the rest; then the works coded in full; then
the other titles in scope; then every new title as it is added.

## Final message

Under 150 words: titles done, episode dossiers written, pages fetched, dialogue checks, and what
you could not find.
