# Project handoff: Genetics on Screen

State as of 2026-11-21. Read this first in a new session.

## What this is

A database and static website of fiction films, series and TV episodes in which genetics or geneticists play a part, with an evaluation of how each portrays genetics. The curator (Jose, a geneticist) makes the methodological decisions; Claude coordinates agents and builds the tooling. The website is published at **jblanca.net/movies/**, menu entry "Cine y genética".

## Data (single source of truth: `data/titles/<imdb_id>.json`)

- **338 entries:** 16 documentaries plus 4 titles excluded via `site_exclusion` are not published, so **318 titles are on the site**.
- **Schema:** `data/schema/title.schema.json`. **Rules:** `data/README.md`. **No nulls:** missing values use sentinels (`pending`, `not_classified`, `not_applicable`). **Provenance on every value:** `origin` (curator / ai / wikidata), `reviewed`, `sources`, and `process` for the evaluation (agreed / adjudicated / curator).
- **Main fields:**
  - titles in three languages, type (film / series / episode), documentary flag, episode details, IMDb and FilmAffinity links;
  - `image`: a WebP poster, 317 have one (episodes use their season's DVD/Blu-ray cover where one exists; see `agents/posters_v2/`);
  - `curator_note`: the curator's original Spanish notes, protected;
  - `plot.en` and `genetics_summary.en`: AI-written, sourced, `reviewed: no`;
  - `evaluation`: `overall_portrayal`, `intervention_outcome`, and `practitioners`, a list of {name, role, research_purpose, purpose_valence, framing, affiliation, rationale};
  - `themes`: a 23-keyword vocabulary;
  - `tags.genre`: from Wikidata. `tags.content` and `tags.audience` are still pending;
  - `curator_rating`: the curator's archived original ratings;
  - `site_exclusion`.
- **Dossiers:** `data/dossiers/<id>.md`, about 1,500-word source-grounded accounts per title (local model, or Claude web research for 17). They're used for evaluation and not published.
- **Caches** (git-ignored): `data/sources/` (raw source texts) and `data/cache/http/` (every download).

## Conventions (important)

- **Python:** always `uv run`, Python 3.15 (see `pyproject.toml`).
- **Edits:** every entry edit goes through `scripts/update_entry.py`. New entries go through `scripts/add_entry.py`. Never write the JSON files directly; agents run in parallel.
- **Downloads:** every download goes through `scripts/webget.py`, which caches and identifies the project with the contact URL https://jblanca.net/movies/ (approved by the curator). Agents use `uv run scripts/webget.py URL`.
- **Agents:** give each agent its own scratch folder. Agents never commit; Claude commits after checking.
- **Validation:** `uv run scripts/validate.py`.

## Evaluation (rubric v6: `agents/evaluate_titles.md`)

- **Two raters:** Claude (no web, from the dossiers) and the local Qwen3.6-27B in LM Studio (`scripts/eval_local.py`; load it with `lms load qwen/qwen3.6-27b -c 32768`).
- **Adjudicator:** settles disagreements, with the brief `agents/adjudicate_v6.md`.
- **Curator rulings:** `agents/curator_rulings.json`, 11 titles. They're final and serve as worked examples.
- **Key curator decisions encoded in the rubric:**
  - judge as the makers intended, for the audience of their time (eugenic propaganda counts as a positive portrayal);
  - the portrayal follows what the genetics leads to and how the story ends, not who is to blame;
  - follow the main topic;
  - hollow happy endings are negative;
  - happiness built on deception about identity is never positive (mixed if sincere, as in *Swan Song*);
  - good people tempted by genetics make the portrayal negative;
  - good genetics against bad genetics (science co-opted by corporations or institutions) is mixed;
  - profit is a selfish aim; defence is positive and aggression negative;
  - lab-held viruses and bioweapons count as genetic; DNA-keyed technology counts.
- **Results imported:** 148 adjudicated, 163 agreed, 11 curator (`scripts/import_evaluation.py`, source `agents/eval_v6/`).
- **Main-page pies (fiction):** "Does genetics cause harm?" (Yes 91%) and "Is there a villainous geneticist?" (Yes 72%), Yes first, with a link to the statistics page.
- **Statistics page** (`statistics.html`, `site_src/static/stats.js`): a client-side dashboard. Theme badges at the top (none selected = all; several = titles with any of them) filter every chart: titles per decade (before 1970 grouped), four evaluation pies, negative, mixed and positive per decade, geneticist framing by affiliation, and genre counts split by portrayal. Data is embedded by `stats_records()` in `build_site.py`.
- **Notes for the curator:** `agents/eval_v6/notes.md` and `agents/eval_v6/adjudication_notes.md`, with the close calls (*Rampage*, *The Origin of Species*, *Minority Report*, *Godzilla vs. Biollante*, *Replicas*…).

## Website

- **Build:** `scripts/build_site.py` (Jinja2 templates in `site_src/`, MiniSearch, inline SVG pies) writes to `_site/`. Preview it with `python3 -m http.server 8765 --directory _site`.
- **For jblanca.net:** `scripts/build_for_web.sh OUTPUT_DIR` is the stable interface. The website repo `/Users/jose/webs/web_jblanca` (Zensical; another Claude session, "web-jblanca") calls it in `building_scripts/build_web.py`. Never edit that repo from here.
- **Rules:** fiction only; documentaries and `site_exclusion` entries are left out. Pies use green for positive, amber for mixed, red for negative and grey for neutral (palette validated for colour blindness). The curator dislikes academic hedging on the site: no "preliminary" labels.

## Recently done

- **The 6 virus/DNA titles were re-evaluated under the new pathogen rule and imported** (`agents/eval_v6_virus/`).
  - *Outbreak* and *7aum Arivu*: mixed. *28 Days Later* and *The Walking Dead: World Beyond*: negative. *Tomorrowland*: positive (low confidence). *Spiral*: unchanged (its virus is a supernatural curse).
  - Judgement calls for the curator: Spiral (could Sadako's curse count as a bioweapon?); Tomorrowland positive vs neutral.
  - The rater suggested a `dna_technology` keyword for DNA-keyed devices.

## Open items (ask the curator before acting)

1. **Content and audience tags:** the vocabulary draft `agents/tags_vocabulary_draft.md` awaits the curator's review. Then the local model tags all titles, with a 10% Claude spot-check.
2. **Statistics page:** for example, practitioner framing by affiliation (corporations, the military and criminals are mostly villains; academia has more heroes than villains), trends by decade, themes.
3. **Story analysis:** `docs/methodology_story_analysis.md`. Slots (including the curator's "Why do things go wrong?": power and abuse, hubris, malice, accident), story beats, clustering, typical stories per tag.
4. **Spanish version of the site:** texts have `es` fields, still pending.
5. **Curator review:** texts are all `reviewed: no`; `agents/reports/curator_note_issues.md` lists 37 possible errors in the curator's own notes.
6. **Recurring keyword proposals from raters,** not adopted yet: immortality / life_extension, ancestry, dna_identification, reproductive_technology, memory/identity in clones.

## Lessons

- **Keep the Mac awake during long agent runs** (`caffeinate -i`): sleep interrupted the agents once. Interrupted agents can be resumed with SendMessage; they write incrementally.
- **Reasoning effort for local dossiers:** use `"reasoning_effort": "none"`, otherwise the Qwen models spend all their tokens thinking. Evaluation keeps reasoning on.
- **LM Studio context:** if the model gets unloaded, LM Studio's automatic reload uses an 8K context and an idle timeout, and dossier and evaluation prompts then fail with HTTP 400. Load it explicitly (`lms load qwen/qwen3.6-27b -c 32768 --parallel 4`) and check `lms ps` before long runs. `agents/classify_pass3/run_guarded.sh` reloads at 32K between batches.
- **Candidates before entries:** `fetch_sources.py` and `build_dossier.py` take `--candidates FILE` (and `--out-dir`), so new candidates get sources and dossiers before classification and nothing is read twice.
- **Wikimedia** throttles clients without a contact in the User-Agent (already handled in `webget.py`).
