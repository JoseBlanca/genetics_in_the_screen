# Project handoff: Genetics on Screen

State as of 2026-12-11. Read this first in a new session. **The work in progress is the subtitle discovery run: see "Ongoing: subtitle discovery" below.**

**Before the next coding batch:** apply every item of `runs/codification/pending_problems.md` (rule changes waiting, among them the new warnings step). Nothing in it may be skipped.

## What this is

A database and static website of fiction films, series and TV episodes in which genetics or geneticists play a part, with an evaluation of how each portrays genetics. The curator (Jose, a geneticist) makes the methodological decisions; Claude coordinates agents and builds the tooling. The website is published at **jblanca.net/movies/**, menu entry "Cine y genética".

## Data (single source of truth: `works/entries/<imdb_id>.json`)

- **1953 entries** (273 added by discovery run 1 on 2026-12-09, 193 net by run 2 on 2026-12-10, 169 by run 3 on 2026-12-11, then the curator review of 2026-12-11 (series entries added, episodes moved out to `replaced_episodes/`), then 155 by run 4 on 2026-12-11, 142 by run 5 on 2026-12-12 and 47 by the curator's review of run 5's doubts the same day, then 126 by run 6 on 2026-12-13 and 112 by run 7 on 2026-12-14; the publishable counts below are from before run 4). 16 documentaries, 4 `site_exclusion` titles and 62 titles in no scope group are not published, so **1289 titles qualify for the site**: 1120 in the default view (genetics plot theme or eugenics) and 169 more behind the "Titles" filter (genetics mentions, nature vs nurture).
- **Scope** (`scope` field, rules in `docs/agent_docs/evaluate_titles.md`, "Scope: groups and prominence"): groups `genetics` (prominence `plot_theme` or `mention`), `eugenics`, `nature_nurture` (with a stance: nature / nurture / both) and `forensics`. A title can be in several. Counts of publishable titles (2026-12-11): genetics plot theme 1092, mention 126, eugenics 74, nature vs nurture 101, forensics (always alongside another group) 44. An empty group list means out of scope: kept in the database, not published. **Forensics-only titles are out of scope** since the curator ruling of 2026-12-11 (39 entries set to no group); `forensics` is recorded only alongside another group, so the site's "DNA forensics" filter in `code/build_site.py` now shows only such titles.
- **Schema:** `works/schema/title.schema.json`. **Rules:** `works/README.md`. **No nulls:** missing values use sentinels (`pending`, `not_classified`, `not_applicable`). **Provenance on every value:** `origin` (curator / ai / wikidata), `reviewed`, `sources`, and `process` for the evaluation (agreed / adjudicated / curator).
- **Main fields:**
  - titles in three languages, type (film / series / episode), documentary flag, episode details, IMDb and FilmAffinity links;
  - `image`: a WebP poster, 687 have one (episodes use a season DVD/Blu-ray cover or an episode still where one exists; logos and title cards were removed; see `runs/archive/posters_v2/` to `posters_v5/`);
  - `curator_note`: the curator's original Spanish notes, protected;
  - `plot.en` and `genetics_summary.en`: AI-written, sourced, `reviewed: no`;
  - `evaluation`: `overall_portrayal`, `intervention_outcome`, and `practitioners`, a list of {name, role, research_purpose, purpose_valence, framing, affiliation, rationale};
  - `themes`: a 28-keyword vocabulary (`bioweapon`, `donor_conception`, `regeneration`, `post_apocalyptic` and `zombies` added 2026-11-22/23; `post_apocalyptic` is the only theme that applies to the setting alone);
  - `tags.genre`: from Wikidata. `tags.content` and `tags.audience` are still pending;
  - `curator_rating`: the curator's archived original ratings;
  - `site_exclusion`.
- **Dossiers:** `works/dossiers/<id>.md`, about 1,500-word source-grounded accounts per title (local model, or Claude web research for 17). They're used for evaluation and not published.
- **Caches** (git-ignored): `works/sources/` (raw source texts) and `cache/http/` (every download).

## Conventions (important)

- **Python:** always `uv run`, Python 3.15 (see `pyproject.toml`).
- **Edits:** every entry edit goes through `code/update_entry.py`. New entries go through `code/add_entry.py`. Never write the JSON files directly; agents run in parallel.
- **Downloads:** every download goes through `code/webget.py`, which caches and identifies the project with the contact URL https://jblanca.net/movies/ (approved by the curator). Agents use `uv run code/webget.py URL`.
- **Agents:** give each agent its own scratch folder. Agents never commit; Claude commits after checking.
- **Validation:** `uv run code/validate.py`.

## Evaluation (rubric v6: `docs/agent_docs/evaluate_titles.md`)

- **Two raters:** Claude (no web, from the dossiers) and the local Qwen3.6-27B in LM Studio (`code/eval_local.py`; load it with `lms load qwen/qwen3.6-27b -c 32768`).
- **Adjudicator:** settles disagreements, with the brief `docs/agent_docs/adjudicate_v6.md`.
- **Curator rulings:** `docs/curator_rulings.json`, 13 titles. They're final and serve as worked examples.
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
- **Only genetics plot themes and eugenics titles are rated** (608). Mentions, nature-vs-nurture-only and forensics-only titles get `not_evaluated`; nature vs nurture has its own stance instead.
- **Results imported:** the original 322 in `runs/archive/eval_v6/` (148 adjudicated, 163 agreed, 11 curator); discovery pass 3 in `runs/archive/eval_new/` (152 adjudicated, 160 agreed), `eval_new2/` (13 redone from rebuilt dossiers), `eval_nn/` (8 nature-vs-nurture titles) and `eval_mando/`. Import with `code/import_evaluation.py --dir DIR`.
- **Main page:** a "Titles" select (URL parameter `show`): genetics and eugenics (default), genetics plot theme, all genetics, eugenics, nature vs nurture, forensics, all.
- **Main-page pies (fiction):** "Does genetics cause harm?" (Yes 91%) and "Is there a villainous geneticist?" (Yes 72%), Yes first, with a link to the statistics page.
- **Statistics page** (`statistics.html`, `site/static/stats.js`): a client-side dashboard. Theme badges at the top (none selected = all; several = titles with any of them) filter every chart, and the same "Titles" select sets the scope: titles per decade, a nature-or-nurture pie and per-decade lines (before 1970 grouped), four evaluation pies, negative, mixed and positive per decade, geneticist framing by affiliation, and genre counts split by portrayal. Data is embedded by `stats_records()` in `build_site.py`.
- **Notes for the curator:** `runs/archive/eval_v6/notes.md` and `runs/archive/eval_v6/adjudication_notes.md`, with the close calls (*Rampage*, *The Origin of Species*, *Minority Report*, *Godzilla vs. Biollante*, *Replicas*…).

## Website

- **Build:** `code/build_site.py` (Jinja2 templates in `site/`, MiniSearch, inline SVG pies) writes to `_site/`. Preview it with `python3 -m http.server 8765 --directory _site`.
- **For jblanca.net:** `code/build_for_web.sh OUTPUT_DIR` is the stable interface. The website repo `/Users/jose/webs/web_jblanca` (Zensical; another Claude session, "web-jblanca") calls it in `building_scripts/build_web.py`. Never edit that repo from here.
- **Rules:** fiction only; documentaries and `site_exclusion` entries are left out. Pies use green for positive, amber for mixed, red for negative and grey for neutral (palette validated for colour blindness). The curator dislikes academic hedging on the site: no "preliminary" labels.

## Pipeline for new titles

1. **Discovery** (`docs/agent_docs/discover_titles.md`): candidates JSON (search genetics, eugenics and nature vs nurture actively; forensics only when found).
2. **Sources and dossiers for candidates:** `fetch_sources.py --candidates FILE`, then `build_dossier.py --candidates FILE --out-dir DIR --model qwen/qwen3.6-27b`. Dossiers of rejected candidates stay in `runs/archive/classify_pass3/dossiers/` (git-ignored).
3. **Classify and tag scope** from the dossiers (Claude agents, `runs/archive/scope_tagging/brief.md`); doubtful calls go to the curator on a review page (`runs/archive/review_doubts/` is the model: evidence quotes from raw sources plus a suggestion, answers stored in the page's database).
4. **Add:** `runs/archive/new_titles/prepare_add.py` (titles from Wikidata) → `add_entry.py`; set scope with `update_entry`; copy dossiers to `works/dossiers/`.
   Then **enrich** each dossier (`docs/agent_docs/enrich_dossiers.md`, Claude agents; a series gets episode dossiers in `works/dossiers/episodes/`).
5. **Texts, themes and Opus rating** in one pass per dossier (`runs/archive/new_titles/brief_texts_eval.md`).
6. **Qwen rating** (`eval_local.py`), **adjudication** (`prepare_adjudication.py --dir`, `docs/agent_docs/adjudicate_v6.md`), **import** (`import_evaluation.py --dir`).
7. **Genres** (`wikidata_genres.py`, `assign_genres.py`) and **posters** (`fetch_posters.py`, then a visual review: series logos must be replaced).

## Dialogue (subtitles), started 2026-12-09

- **Why:** the dialogue is first-hand evidence (what characters say about genetics, mention vs plot theme, vocabulary), strongest where Wikipedia is thin (episodes). Not yet used by dossiers or evaluation: how to use it is the curator's decision.
- **Tool:** `code/opensubtitles.py` (`search`, `download`, `verify ID yes|no`, `status`), OpenSubtitles REST API through `webget.py`. Credentials in `~/.config/opensubtitles/credentials` (outside the project, mode 600). Free account: **20 downloads a day**, reset at 00:00 UTC; searches are free.
- **Output:** `works/sources/<id>/dialogue/` (srt, dialogue-only txt, meta.json), deliberately not in the sources manifest. Availability in `runs/subtitles/availability.json`: English subtitles for 131/133 episodes, 435/484 films, 94/108 series.
- **Files are often mislabelled** (wrong episode under the right label), so every download is `verified: pending` until checked against the dossier (guest characters and plot devices, not recurring characters). Episodes are matched by title, falling back to series + season + number. Rejected files are blocked and the next candidate is tried.
- **Queue:** episodes first, then films with the thinnest sources. Series entries: which episodes to fetch is still to be decided.
- **Daily job:** launchd `net.jblanca.subtitles` (`~/Library/LaunchAgents/net.jblanca.subtitles.plist`) runs `code/subtitles_daily.sh` at 09:00; log in `runs/subtitles/daily.log`. It removes itself after 2027-02-09 or when the queue is empty. Downloads still need verifying (`opensubtitles.py status`).
- **OPUS corpus kept (2026-12-16):** downloaded again to `cache/opus/opensubtitles_v2024_raw_en.zip`; **never delete it** (curator: it is used to complete the dialogue of the other works); `subtitle_corpus.py get ID` extracts any title's or episode's dialogue on demand (index `cache/opus/hits/members.json`).
- **OPUS corpus (2026-12-09):** `code/subtitle_corpus.py`. The OPUS OpenSubtitles v2024 English dump (36 GB, 444,501 IMDb IDs; folders are `<imdb>` or `<episode>_<series>_<season>_<number>`) was scanned once and deleted. Kept (git-ignored): `cache/opus/hits/` (every line with a genetics term, for re-scoring), `cache/opus/texts/` (full dialogue of the 25,827 new fiction titles scoring >= 3), and `works/sources/<id>/dialogue/opus_en.txt` for 572 of our titles (14/14 hand-checked episodes were right). The API queue now skips those, leaving 49 titles.
- **Discovery prefilter (no AI):** term classes with weights; DNA next to police words is `dna_forensic` (worth 0), DNA about family ties `dna_kinship`; idioms, the name Gene, cloned phones dropped; non-fiction by IMDb genre (`cache/imdb/`). Output `runs/subtitle_discovery/scores.tsv`. Recall on our plot-theme titles in the corpus: 400/431 at score >= 1, 364 at >= 4, 306 at >= 8 (new fiction titles: 42k, 14k, 6k). Misses are mostly stories that never name the science (*Never Let Me Go*). *Evil* "C Is for Cop" scores 10. Next: a local-model pass reading full dialogue in descending score order, stopping when the yield falls.
- **Discovery run 1 (night of 2026-12-09):** 273 entries added from the OPUS dialogue (741 -> 1014). **Run 2 (2026-12-10):** 1014 -> 1207. Details and how to continue: "Ongoing: subtitle discovery" below.

## Recently done

- **Who counts as changed, 2026-12-28.** A being used to count as changed when an act that modifies affected it, though the
  coding also lists there those only harmed or helped by the change of another. Now `code/changed_beings.py` gives what each
  such act is to each of them: `changed`, `aimed_at` (failed, refused or stopped), `exposed` (reached, not changed) or
  `bystander`. The coding shows most; the rest were read one by one: `source_data/changed_beings.csv`. A new work with an
  unclear being stops the build and names it; so does a decision that matches nobody.
  - **What moved in v1:** `harm_problems/`: genetic research with harm not sought 250 -> 249 of 441 storylines (57% -> 56%),
    genetic technology 348 -> 347 (52%). `deeds/` and `creation/`: 720 -> 718 cases, six of them changed or gone; no
    conclusion. `runs/beings/results/deeds_correction.md` compares old and new.
  - **An attempt that failed still counts as altering** in the deeds (the ruling of 2025-12-25), not as changed in the harm table.
  - **Genetic care and third parties (the curator, 2026-12-28).** A genetic `care` no longer counts as altering by itself: each of
    the 87 by practitioners was read twice (`runs/care/`, `source_data/genetic_care.csv`; a new work with one that nobody read stops
    the build). `genome` alters; `body`, `informed` (a stomach removed for an inherited risk) and `not_shown` are the new act
    `treat`, between observe and use, in the tables and named at the foot of the panels; `shelter` (hiding a child) is no genetic act.
    Who only loses or gains goods by the making or use of something else is a third party: no cost, kept in `third_party_loss`.
    `deeds/`, `creation/`: 718 -> 716 cases; who alter 253 -> 220, villains 55% -> 57%. Effects: `runs/beings/results/deeds_correction.md`.
  - **Not corrected:** `results/plots/moves.csv` (`code/analysis/plot_moves.py`), a cross-check of the trial that nothing
    else reads; it has the old reading.
- **Beings regarded as somebody, and resistance: two pilots, 2026-12-28.** The full coding of the beings (416 works, `runs/beings/private/plan_main.md`) was
  finished on 2026-12-29: `runs/beings/results/main_results.md` (results, reliability, limits, figures to replace). Resistance is **not launched**: it waits for the
  curator's review. Follow-up of the same day:
  `position_harm_and_mind.md` there (any moral position, later harm, timing, blind review of who is a person; the settled `mind` is right, the analysis had read only the first state) and `runs/beings/figure/`.
  **The curator's blind validation is out:** `runs/beings/human_validation/validation_form.html`. Never name its cases, nor why they were drawn, to the curator before both rounds are done (`private_do_not_open/PLAN.md`; read the
  answers with `compare.py`; test any text for them with the key). Kept apart from the settled coding.
  The pilots:
  `runs/beings/results/validation2.md` and `runs/resistance/results/pilot.md` (results, sheet changes, costs). The settled coding misses escapes, so the
  works to code twice are not chosen by it alone. The earlier reading of 78 scientists (`chain.md`: 22/0, 24/0, 1/14) leaned on the verdicts: do not use it.
- **Do good intentions turn out well?, 2026-12-28.** `results/why_they_fear_us/v1/intentions/`: how the work of each field
  turns out when all its central practitioners mean well and when somebody is selfish, in the five columns of
  `harm_problems/`. The table is made by `code/practitioner_intentions.py` (its heading has the rules), the figure by
  `code/analysis/intention_outcome.py`; whether armies defend or invade is read by hand (`source_data/army_stances.csv`).
  The gap is clear for naturalists and doctors (small groups), small in genetics, absent in medical research.
  - **Open:** telling shared knowledge from prestige waits for a later recoding; 13 works depend on an army whose stance is
    not told (listed in the README there).
- **When each topic was talked about, 2026-12-23.** The curator's idea: the fears about applied genetics entered and
  left public attention at different times. Counting discussion is enough for now (no coding of articles).
  - **Kept in v1:** `results/why_they_fear_us/v1/books_and_films/` (`code/analysis/topics_books_films.py`): nine topics,
    each with its share in US books, in fiction books and in our films, scaled to its own peak. The book data are Google
    Ngram: `source_data/ngram/` (`words.csv` is written by hand, `shares.csv` comes from `code/collect_ngram.py`). The
    themes chart now marks cloning with 1971 (Watson's article) and 1997 (Dolly) instead of 1978.
  - **Exploration only:** `runs/explore/public_interest/`: twelve topics in US books, the two waves of cloning, body
    versus procedure (fiction gives more attention to fears about bodies than about procedures; the timing is not clearly
    supported), and the UK Parliament counts (`hansard_uk.csv`, 1900-2024). In Parliament most topics nearly vanish after
    their peak, while books keep using their words. No chart of the Parliament counts yet: `figure.py` there is
    unfinished and not in git.
  - **Not used:** the NYT and Guardian APIs (they need free keys) and opinion polls (probably not continuous).
- **Audience and production data, collected 2026-12-18/19:** `code/collect_success.py` writes `source_data/success/`
  (its README describes the files). v1 reads the IMDb votes from it. `pageviews.tsv` (89 MB) is not in git;
  `uv run code/collect_success.py pageviews` collects it again.
- **Batch 2 coded, 2026-12-21/22.** 94 more works (main run 91 settled: 86 full, 5 tags only; fresh check 3), every
  coder blind as a separate headless session (`runs/codification/batch2/launch_agent.sh`, `run_waves.sh`,
  `usage_now.sh`). The coding store `works/codings/` holds 192 works (pilot 98 + batch 2 94); `results/codings/`
  rebuilt from it (the `run` column tells pilot from batch 2; `participants.csv` has `origin_end`,
  `origin_changed_at`). Costs: `runs/codification/batch2/main/costs.md` (~63M tokens). The curator's scope answers:
  `runs/codification/batch2/main/scope/curator_answers.md`. The agents' feedback, digested:
  `runs/codification/batch2/feedback_review/`; the curator's decisions on it are in the sheets ([R 2026-12-22]) and
  listed at the end of `runs/codification/pending_problems.md`. **Batch 2 keeps the codes of the old rules**; before
  the analyses check: AC-H1 entries for monsters and powers (`what_makes_us`), the portrayal of *The Fly II* and
  *Tekken*, warnings entered for rescue harms (W6b), carry-over values of elements cited on both poles.
- **Discovery pass 3:** 373 titles added, plus 29 nature-vs-nurture titles (`runs/archive/new_titles/`, `runs/archive/new_titles_nn/`). All rated, texted and postered.
- **Curator review of 54 doubtful scope and rating calls** applied (`runs/archive/review_doubts/`): 15 titles out, eugenics removed from 5.
- **Data errors fixed** (`runs/archive/fix_data/report.md`). *Frank Herbert's Dune* had the video game's IMDb ID and was moved to tt0142032.
- **Scope audit** of radiation-caused mutations and a 60-title sample of older entries (`runs/archive/scope_audit/`): 53 of 60 older titles were right; the curator's 17 answers are applied. Radiation, nuclear or chemical mutations count only when the story frames them in genetic terms.

## Ongoing: subtitle discovery (continue here)

Finding new titles by reading the dialogue of the OPUS corpus titles in `runs/subtitle_discovery/`. The entries and dossiers it added are all committed (the last 237 on 2026-12-23), and so are the batch folders (2026-12-31).

**Pipeline.**
1. `reading_order.txt`: 25,536 new fiction titles with prefilter score >= 3, in descending score order (from `scores.tsv`).
2. Qwen reads each title's full dialogue and says whether it is fiction and which scope groups apply (`code/triage_dialogue.py run`, output appended to `reading.jsonl`). It resumes by itself: `--limit N` reads the next N unread titles.
3. `make_batch.py` takes the titles Qwen cleared, drops those already dispatched (`dispatched.json`), in the database or whose series is, groups episodes by series, writes `batches/bNNN/` (`input.json`, `candidates.json`) and fetches web sources (`fetch_sources.py --candidates`). `--pending` only counts what waits.
4. One Opus agent per batch (general-purpose subagent, background) follows `brief_opus.md`: for each title it adds the entry (`add_entry.py`), writes an Opus dossier, patches plot, genetics summary, scope and themes, and puts a rubric v6 rating (only for genetics plot themes and eugenics) in the batch's `evaluation.json`, not in the entry. It also writes `decisions.json`, `doubts.json`, `leads.json`. Prompt used:
   > You are a decision agent for the "Genetics on Screen" project at /Users/jose/analyses/film_and_genetics (run commands from that folder; run Python with `uv run`). Read and follow `runs/subtitle_discovery/brief_opus.md` exactly. Your batch folder is `runs/subtitle_discovery/batches/bNNN/` (input.json is there). Other agents are working on other batches in parallel: write only in your folder, and change entries only through code/add_entry.py and code/update_entry.py. Do the work yourself: do not spawn or fork other agents. Never commit. Finish with the report the brief asks for.
5. `summarize.py` writes `summary.md` (yield per 100 titles read, decisions, the added list, doubts, leads). Then `uv run code/validate.py`.

**Curator rules for this run.**
- An independent genetics episode (like *Evil* S2E6) is added as an episode; genetics as a recurring theme adds the series as one entry. A genetics arc in only one or two seasons of a long series is a doubt.
- **Doubts are not added, and not reviewed** (ruling of 2026-12-10). They stay recorded in each batch's `doubts.json`, nothing more. No review page. Exception: on 2026-12-12 the curator reviewed run 5's 99 doubts in conversation (next section, "Curator review of run 5 doubts").
- **Series rulings** (2026-12-10, `curator_series/rulings.md`): *Stargate: Atlantis* and *Roswell, New Mexico* added as series (genetics built into the series' world, or a season-long arc); the 7 Atlantis episode entries were replaced by the series and moved to `curator_series/atlantis/replaced_episodes/`. *Stargate SG-1* was first kept as episodes, then made a series on 2026-12-11 (see "Curator review of runs 2 and 3"). Criterion: series when the genetic plot spans at least a season, episodes when it is one or two episodes.
- Reconsider every day with the titles seen that day (yield, quality of the additions) before the next run.

**How to run a night** (the Mac must stay awake: `caffeinate -i`; check `lms ps` shows qwen/qwen3.6-27b loaded with ctx 49152, parallel 4):
```
uv run code/triage_dialogue.py run runs/subtitle_discovery/reading.jsonl --ids runs/subtitle_discovery/reading_order.txt --limit 600 --workers 2 >> runs/subtitle_discovery/reading.log 2>&1
```
Qwen does about 65 titles an hour (2 workers give no gain over 1, but no loss either). Meanwhile, in the session: a background loop waits until `make_batch.py --pending` reports 12 or more cleared titles (or the reader has ended), runs `make_batch.py`, and launches an Opus agent on the new batch; at most about 4 agents at a time. When the reader ends, flush the rest with `make_batch.py` until it prints nothing, wait for all agents, then `summarize.py` and `validate.py`.

**Run 1 results** (ranks 1-717): Qwen cleared 572; Opus decided 485 (41 batches): 233 added, 52 episodes covered by 23 series entries, 132 doubts, 35 rejected, 28 mislabelled dialogue files (`not_this_title`), 5 already in the database. Added per 100 titles read by rank window: 55, 42, 40, 35, 36, 37, 35; flat at about 35, so the list is far from exhausted. Of the 273 added, 240 are genetics plot themes.

**Run 2 results** (ranks 718-1317, batches b042-b070): Qwen cleared 388; Opus decided 339: 185 added, 14 added as series, 99 doubts, 28 rejected, 12 `not_this_title`, 1 already in the database; 198 new entries, plus the two curator series (Atlantis, Roswell) minus the 7 Atlantis episodes. Candidates added per 100 titles read: 38, 38, 32, 25, 36, 30 (slowly falling from about 35). `webget.py` fails on non-ASCII URLs (UnicodeEncodeError; percent-encode as a workaround). Fandom wikis refuse plain fetches (403); agents read them through `api.php?action=parse`. Next run starts at rank 1318.

**Run 3 results** (ranks 1318-1917, batches b071-b095, night of 2026-12-10/11): Opus decided 298 titles: 148 added, 22 added as series, 77 doubts, 37 rejected, 14 `not_this_title`. Entries 1207 -> 1376, all valid. Added per 100 titles read: 27, 31, 22, 14, 33, 40 (ranks 1501-1700 were dense with *Teenage Mutant Ninja Turtles* and other cartoons that Qwen ruled out). Next run starts at rank 1918. The curator reviewed its points together with run 2's pending items on 2026-12-11 (next paragraph).

**Run 4 results** (ranks 1918-2517, batches b096-b122, 2026-12-11; commit 0ac0cbb): Opus decided 315 titles: 140 added, 15 added as series, 87 doubts, 53 rejected (the forensics-only and *Ben 10* sequel rulings applied), 20 `not_this_title`. Entries 1371 -> 1526, all valid. Added per 100 titles read: 25, 32, 23, 24, 35 (ranks 2001-2500), below runs 1-2 (about 35-40). Next run starts at rank 2518. Points for the curator from this run:
- Series added: *Sherlock Holmes in the 22nd Century*, *Star Trek: Prodigy* (augment arc in the second half of season 1 only), *Krypton* (genetics + eugenics), *Roswell* (1999; separate from *Roswell, New Mexico*), *The Kidnapping Day*, *The Gifted: Graduation*, *The One*, *The Crossing* (genetics + eugenics), *Betterman*, *Lego Jurassic World: The Secret Exhibit*, *No Ordinary Family* (b098 had left it a doubt; b109 added it), *Project ARMS*, *Halo: The Fall of Reach*, *The Village: Achiara's Secret*, *P.I. Meena*, *The Man in the High Castle* (genetics + eugenics, through Thomas Smith's inherited disease and the Reich's euthanasia; the agent's least certain call).
- Calls to check: *Babylon 5* "Darkness Ascending" given eugenics (a telepath-breeding plan only negotiated); parodies added as plot themes (*The Tick*, *Ren & Stimpy*); *Secrets of Sex* (anthology, one segment) as plot theme; *Fantastic Four* (2005) plot theme although *First Steps* is excluded; *Grey's Anatomy* S9E20 plot theme while S9E18-19 are mentions; *Neon City* eugenics resting on the dialogue; very slight mentions (*Magellan*, *Love Trilogy: Reborn*).
- Series questions raised as doubts: *Star Trek: Enterprise* (11 episodes in the database; Suliban and Augment arcs), *Rick and Morty* (third batch to raise it), *Royal Pains* (third batch), *Gotham*, *Falling Skies*, *Kim Possible*, *The Feed*, *Missions*, *Blood & Treasure*. And the forensics edge case *HIP* S2E7: paternity deduced from recessive inheritance (b107).

**Run 5 results** (ranks 2518-3117, batches b123-b149, night of 2026-12-11/12): Opus decided 317 titles: 128 added, 14 added as series, 100 doubts, 64 rejected (forensics-only and *Ben 10* sequel rulings applied), 11 `not_this_title`. Entries 1526 -> 1668, all valid. Added per 100 titles read: 16, 28, 21, 22, 33 (ranks 2601-3100), lower than run 4 (25-35); the list now reaches many older films and long-running procedurals with one-scene genetics. Next run starts at rank 3118. Points for the curator from this run:
- Series added: *Painkiller Jane* (2007), *Dani Who?*, *A come Andromeda* (1972; separate from the 2006 remake in the database), *The Knick* (eugenics only; Gallinger's arc in season 2 of 2), *iZombie* (man-made zombie virus, pathogen rule), *Hades Project Zeorymer*, *My Fair Lady* (KBS 2016, Niemann-Pick and gene therapy), *Cordon* (its remake *Containment* is in the database), *Cagaster of an Insect Cage* (genetics + eugenics), *Needless*, *V* (2009; genetics + eugenics; the original *V* has two episode entries), *Patrik Pacard*, *Generation Z* (2024), *Blood* (Korean, 2015). Several rest on thin sources (low-confidence ratings: *Painkiller Jane*, *Dani Who?*, *Needless*, *Cagaster*, *My Fair Lady*, *Blood*).
- Calls to check: *Rick and Morty* "Rick Potion #9" added as an episode while the series question is still open; *Needless* added as a series (b139) after b127 left an episode a doubt suggesting reject; *Wonder* (2017) as plot theme on one scene of heredity; *Voyager* "Infinite Regress" (an anti-Borg pathogen never framed in genes); *Ghosted* (2023) plot theme for a DNA-encrypted weapon passcode; *Chicago Med* "Trust Your Gut" plot theme vs "For the Want of a Nail" mention; *Stitchers* "Fire in the Hole" (a natural strain merely held in a lab); *Prophecy* (1979, chemical mutagen framed as chromosome damage, the paper mill as practitioner); *The Blacklist* "The Cyprus Agency" left without eugenics (commercial breeding); one-line genetic framings added (*Collective Invention*, *Archie's Weird Mysteries*, *Osombie*, *Gintama* film); *Bigfoot Family* as a mention although its prequel is in. *The Spectacular Spider-Man* now has two episode entries; b138 suggests the series instead (lead).
- Series questions left as doubts: *Rick and Morty* (fourth batch), *Gotham* and *Blood & Treasure* (again), *Hemlock Grove* and *Dark Matter* (two batches each), *The Sarah Jane Adventures*, *Snowpiercer*, *Absentia*, *Arctic Circle* (season 1 of 4), *Charité* (eugenics, season 2 of 4), *Made in Oslo*, *Transformers Prime*, *Van Helsing*, *The Strain*, *Arrow* (season-3 bioweapon arc), *Road Rovers*, *Wolfblood*, *Grand Star*, *Runaways*, *Offspring*, *Cells at Work!*, *She-Ra*, *War of the Worlds* (1988), *See You In Time*. b126 also flags *Ben 10: Alien Force* "War of the Worlds Pt. 2" (strongly genetic) as a possible exception to the sequel ruling.
- Mislabelled dialogue pointed to in-scope titles not yet in the database (leads): *Elementary* "Crowned Clown, Downtown Brown" (added in b131), *Regular Show* "Party Re-Pete", *Welcome to Paradox* "Acute Triangle"; also *Lewis* "The Lions of Nemea" Part 2 and *Spiders* (2000).

**Run 6 results** (600 titles read, reading-order ranks 3116-3714, batches b150-b173, 2026-12-12/13). Run 5 had in fact stopped at rank 3115, not 3117. Opus decided 280 titles: 115 added, 11 added as series, 78 doubts (77 records; b170 merged the two *Rattan* episodes into one), 62 rejected (forensics-only and *Ben 10* sequel rulings applied; b155 extended the sequel ruling to the 2016 *Ben 10* reboot), 12 `not_this_title`, 2 already in the database. Entries 1715 -> 1841 (126 new), all valid. Added per 100 titles read: 20, 26, 24, 24, 14, 15 (ranks 3101-3700), lower again than run 5 (16-33). Long-running procedurals and anthologies (*ER*, *Outer Limits*, *Star Trek*) now give mostly mentions. Next run started at rank 3715 (run 7). Points for the curator from this run:
- Series added: *Lego Jurassic World: Legend of Isla Nublar*, *Charmed* (2018; mention, because the lead Macy is a molecular geneticist, on the *Apple Tree Yard* precedent), *Kissing Game* (*Boca a Boca*; gene-edited aurochs), *The Lottery* (sterilising virus from a population-control programme), *Spider-Man Unlimited* (the High Evolutionary's Bestials), *The Fatal Mission* (Unit 731 germ warfare, pathogen rule; thin sources), *Blade: The Series*, *The Venture Bros.*, *Doctor Prisoner* (hereditary disease decides the succession), *Birdy the Mighty* (1996 OVA; arc of episodes 3-4 of 4), *Dogs in Space*. *Ålder okänd* (1991 Swedish miniseries) was added directly as a series.
- Calls to check:
  - Possible duplicate: *The Venture Bros.: Radiant Is the Blood of the Baboon Heart* (b170) was added as a film next to the series entry from b166, whose rationale already covers the film.
  - Scope calls: *The Crown* "Ipatiev House" as a plot theme, although it may be DNA identification only; *Doubting Thomas* as a plot theme plus nature vs nurture; *Psycho IV* as nature vs nurture only; *Degrassi* "Fight for Your Right" (GM-food protest) as a plot theme with no practitioners; *Battle for the Lost Planet*, a weapon keyed to genetic code, given `dna_identification`.
  - Rating calls: *To Get Her* E26 (a wrong Mendelian deduction about colour blindness; the texts say so); *Skin* (2008) rated mixed; *9-1-1: Lone Star* "A House Divided" as a plot theme for one storyline of three.
  - Thinnest mentions: *Totally Spies!* "Totally Busted! Part 1", *Madam Secretary* "Desperate Remedies", *DS9* "The Search, Part II", *Machete Kills*, *The Draft*.
  - Data and consistency: *SPEC: Close* added while b139 left *SPEC: Heaven* a doubt; *M.A.N.T.I.S.* "Ancestral Evil" year set to 1997 (Wikipedia) against IMDb's 1995.
- Series questions left as doubts: *Royal Pains* (fourth batch), *Hunter X Hunter* (2011; Chimera Ant arc), *Swamp Thing* (2019), *The Feed* (again), *Let the Right One In* (2022), *Le mystérieux docteur Cornélius*, *Killjoys*, *Il miracolo*, *Iria: Zeiram the Animation*, *Rattan*, *Us* (2020; the hero is a geneticist), *School Beauty's Personal Bodyguard*, *Haven* (final-season arc), *The Strain* and *The Americans* (again), *Nip/Tuck* (ectrodactyly arc). *Kim Possible* came up again through DNAmy (lead). Notable single doubts: *Akira*, *Baby Geniuses* (also a b161 lead), *False Positive* (2021; possible eugenics), *The Dolls* (1965; "Treatise on Eugenics" segment).
- Leads (26): first or second parts of added stories (*Silent Witness* "Familiar Faces - Part 1", *Body of Proof* "Going Viral, Part 1", *Waking the Dead* "Yahrzeit: Part 1" tt0892727, *SPEC: Close - Incarnation*, *Dallas* "Secrets"); *TMNT* (2014, tt1291150); *[REC] 2*; *Mutant War*; the *Macross Delta* series; *Enterprise* "Cold Front" (tt0572192); *The Resident* S4E12; *Savage Dragon* "Dragonsmasher" (tt1338918); *Birdy the Mighty: Decode*; more *Guardians of the Galaxy* episodes with the High Evolutionary.

**Run 7 results** (600 titles read, reading-order ranks 3714-4313, batches b174-b199, night of 2026-12-13/14). Opus decided 304 titles: 105 added, 8 added as series, 91 doubts, 87 rejected, 12 `not_this_title`, 1 already in the database. Entries 1841 -> 1953 (112 new), all valid. Added per 100 titles read: 10, 7, 30, 18, 24, 21 (ranks 3701-4300); the two low windows were followed by a richer stretch of older genre films. The b185 agent was stopped by a security check on its first (read-only) command and did nothing; a fresh agent then did the batch normally. Next run starts at rank 4314. Points for the curator from this run:
- Pattern: the lab-made or weaponised pathogen rule now admits zombie and outbreak films whose virus is never framed genetically: *Contracted: Phase II* (origin never stated, in only as a weapon), *Potato Salad* (teen spoof), *Rabid* (2019; also matches the 1977 entry), *Absolon*, *Flashpoint* "Priority of Life" (anthrax), *Zombitopia*, *Within the Woods of Undead County*, *The Last Serb in Croatia*. Decide whether a man-made virus alone is enough.
- Thin mentions: b183 added 9 of 12, six of them one-scene mentions (*Last Pair Out*, *The Cat and the Canary* 1978, *Cztery pory roku* (check it is fiction), *Curse of Snakes Valley*, *Project Metalbeast*, *Lycantropus*); also *Bury Me Behind the Baseboard*, *Arrow* "Restoration".
- Calls to check: *Let the Right One In* (2022) added as a series (tt14367168) in b189 although it is a run-6 series doubt awaiting a ruling; *The Visitor* (1979) given eugenics for a cult's breeding programme (Dune precedent); *Lewis* "The Lions of Nemea" Part 2 has forensics and `dna_identification`, Part 1 (tt3695904) neither; *Island of the Doomed* original title German vs Spanish.
- Data: `works/sources/tt1074206/` holds the Wikipedia text of the Indonesian series *Lorong Waktu*, not *The Passage* (Wikidata gives both the ID); *Believe* "Origin" (tt3471120) is a doubt twice (b176 through a mislabelled file, b177).
- Leads worth a look: *Planet of the Apes* (2001, tt0133152; its dialogue file holds the 1968 film), *Flash Gordon* (2007) "Thicker Than Water" (a eugenics purge, possibly the series), *Heroes Reborn*, *Jessica Jones* (series doubt twice), *Doctor Who* "The Empty Child"/"The Doctor Dances", *Man from Atlantis* "Melt Down".

**Curator review of run 5 doubts (2026-12-12).** The curator went through all 99 run-5 doubts in conversation, from a paragraph per title on its genetic content. Every ruling, one line each, is in `runs/subtitle_discovery/curator_review_run5/rulings.md`, with the agents' brief (`brief.md`), work lists and output folders (`singles1-3/`); the new series entries are in `curator_series/<name>/`. Every title ruled in has its scope marked curator-reviewed. Entries 1668 -> 1713, all valid.
- **Series added (13):** *Runaways*, *She-Ra and the Princesses of Power* and *Dark Matter* (mentions), *Grand Star*, *Made in Oslo*, *Snowpiercer*, *Transformers: Prime*, *Hemlock Grove*, *Absentia*, *The Sarah Jane Adventures*, *Arctic Circle*, *See You In Time* (genetics plot themes) and *Charité* (eugenics, season 2). *Needless* (added by b139) kept. A one-season arc in a longer series was accepted as a series here (*Absentia*, *Arctic Circle*, *Charité*); *Arrow*'s season-3 bioweapon arc instead became its two finale episodes (S3E22-23); *Blood & Treasure* and *Gotham* stay as single episodes, not series.
- **Single entries added (32)**, among them sketches and parodies (*Mr. Show* Hitler clones, *Farce Wars*, *Eagleheart* "Quint", *Johnny Bravo*'s Dr. Morceau), nature vs nurture episodes (*Desperate Housewives*, *Criminal Minds* "Masterpiece" with the XYY claim rejected, *The Conners*, *Brain Works*, *Anselmi*, *L&O: CI* "Shibboleth"), one-scene framings the curator found telling (*2012*'s "perfect gene pool", *The Vagabonds*' designer-baby talk), *SVU* "Quickie" (HIV phylogenetics, kept despite the forensics-only rule) and *The Moon Child* (XP, in although never presented as inherited). Two dialogue files were mislabelled: the ruled content belongs to *Stripperella* tt0711786 and *Johnny Bravo* tt0616725, which were added instead of the listed IDs.
- **Out:** the other 49 doubts, including the series questions *Rick and Morty* (and its episode *Rick Potion #9*, added by b123, now with no scope group; its b123 rating is not to be imported), *War of the Worlds* (1988), *Offspring*, *Wolfblood*, *Zoids Wild Zero*, *Van Helsing*, *Cells at Work!*, *The Strain*, *Road Rovers*.
- **Ratings** for the new plot themes and eugenics titles are in the agents' `evaluation.json` files (singles folders and `curator_series/<name>/`), not in the entries.
- **Curator follow-up:** *Grand Star*'s original title set to "La Compagnie des glaces"; *Dark Matter* lowered to a mention (its rating in `curator_series/dark_matter/evaluation.json` is not to be imported); *My Girlfriend Is an Alien* 2.23 and 2.25 added like 2.24 (eugenics + genetics plot theme, `singles4/`; entries now 1715); no `pharmacogenetics` keyword (too precise). Leads: *NightMan* "Knight Life", *Arrow* "The Fallen" / "Al Sah-him" / "Welcome to Hong Kong", *Blood & Treasure* "Mystery at Poison Island".

**Curator review of runs 2 and 3 (2026-12-11).** Every ruling, one line each, is in `runs/subtitle_discovery/curator_review/rulings.md` (patches in the same folder); the series rulings, with reasons, are in `runs/subtitle_discovery/curator_series/rulings.md`. Every title ruled on has its scope marked curator-reviewed (origin curator, reviewed yes). In short:
- **Removed:** *Altered States* (too far from genetics), *Ben 10: Ultimate Alien* (the original *Ben 10* stands for the franchise; sequels not added), and the 39 forensics-only titles under the new rule (among them *Criminal Code*, *The Nest* and *Silent Witness* "History" Part One).
- **Changed:** *Dobie Gillis* "The Fast White Mouse" loses eugenics (individual mate choice is not eugenics); *Roswell, New Mexico* nature vs nurture stance nurture -> both; *Limitless* "Page 44" and *Daybreak* downgraded to mentions; *Alias* "Repercussions" raised to plot theme; *Unhuman* title.original fixed to "Amanut"; *Danny Phantom* "Kindred Spirits" set to S2E17, 2006 (Wikipedia broadcast order; IMDb says S2E14, 2005); *Trigun Stampede* FilmAffinity link fixed.
- **New series entries, each built by an agent in its own `curator_series/<name>/` folder:** *Stargate SG-1* (reverses the ruling of 2026-12-10), *The X-Files* (mythology; standalone episodes kept), *Earth: Final Conflict*, *God's Quiz*, *Appleseed XIII*, *Designated Survivor*, *Justice League Unlimited*, *Riverdale* (nature vs nurture, nature), *Alex Rider*, *Big Hero 6: The Series*, *The Pretender*, *Sanctuary*, *Wolverine and the X-Men*, *Temporarily Dead*, *Black Scorpion* (its agent found DNA cloning in only two episodes; the curator kept the series ruling). Episodes they replace were moved with `git mv` to `curator_series/<name>/replaced_episodes/` (*Strange New Worlds* 2, *SG-1* 11, *X-Files* 9, *Appleseed XIII* 1, *Sanctuary* 1).
- **Stay as episodes:** *Fringe*, *House*, *The 4400*, *Strange Days at Blake Holsey High*; *Silent Witness* "History" has all six parts as episode entries.
- **Confirmed as the agents left them:** all other run-2 pending items and all run-3 series (*X-Men: Evolution*, *24: India*, *Space: Above and Beyond*, *Black Lightning*, *Power Rangers Beast Morphers*, *Speed Grapher*, *War of the Worlds* 2019, *Extinct*, *Seed*, *Pantheon*, *The Time Traveler's Wife* 2022 as a mention, *Jekyll*, *The Fortress*, *Sisters*, *Time After Time*, *Ascension*, *Ceres*, *Almost Family*).
- **Data checks:** the *Wonder Woman* S2E2 numbering, the *Nemesis 3: Prey Harder* title and the *InAlienable* year are correct. Of 648 FilmAffinity links, 580 match Wikidata; Wikidata is wrong for *Swamp Thing*; the 66 with no Wikidata value were all confirmed by web search (`curator_review/fa_check/results.json`). That check noted, unchanged: FilmAffinity years one off for *Wiener Dog Internationals* (2015 vs our 2016) and *The Immortal Wars: Rebirth* (2020 vs 2021); *Only Love* (tt0158051) is a two-part TV miniseries on FilmAffinity but a film here.
- **Do not import** the ratings in batch `evaluation.json` files for titles removed or downgraded (*Altered States* b059, *Ben 10: Ultimate Alien* b066, *Limitless* "Page 44" b068, *Daybreak* b091, and the forensics-only titles). *Alias* "Repercussions" (tt0508635) now needs a rating. The new series entries' ratings are in their `curator_series/<name>/evaluation.json`.
- Still open: the posters of the *Atlantis* (tt0374455) and *Roswell* (tt7588054) series entries and of all new entries (poster step below); the leads (e.g. *Village of the Damned*, 1960, tt0054443, not in the database).

**Known issues to watch.**
- Opus adds generously (e.g. *24* as a series for two bioweapon seasons, *Pinky and the Brain*, parodies such as *2001: A Space Travesty*). The curator has not yet spot-checked the additions.
- Parallel batches can decide related titles differently (*Ruby Red* doubt vs its sequel *Sapphire Blue* added; *Appleseed XIII: Tartaros* doubt vs *Ouranos* added).
- `make_batch.py` skips OpenSubtitles internal IDs (longer than 10 characters) and titles without a name, and has a `SAME_WORK` set for re-edits of titles we have (*Starhunter ReduX*, the *Clone High* revival); extend it if other duplicates recur.
- Mislabelled dialogue is common; the agents check it against the web sources.

**Still to do for the added titles** (runs 1 and later): second Qwen rating (`eval_local.py`), adjudication (`prepare_adjudication.py`, `docs/agent_docs/adjudicate_v6.md`, with the batches' `evaluation.json` as the Claude rating) and `import_evaluation.py`; genres (`wikidata_genres.py`, `assign_genres.py`); posters (`fetch_posters.py` plus visual review); copying their OPUS dialogue (`cache/opus/texts/`) to `works/sources/<id>/dialogue/`. The 92 leads in `summary.md` (related titles the agents noticed while researching, e.g. *X-Men Origins: Wolverine*, *Carnosaur 3*, *20th Century Boys*) are not yet acted on.

## Earlier

- **The 6 virus/DNA titles were re-evaluated under the new pathogen rule and imported** (`runs/archive/eval_v6_virus/`).
  - *Outbreak* and *7aum Arivu*: mixed. *28 Days Later* and *The Walking Dead: World Beyond*: negative. *Tomorrowland*: positive (low confidence). *Spiral*: unchanged (its virus is a supernatural curse).
  - Judgement calls for the curator: Spiral (could Sadako's curse count as a bioweapon?); Tomorrowland positive vs neutral.
  - The rater suggested a `dna_technology` keyword for DNA-keyed devices.

## Open items (ask the curator before acting)

1. **Content and audience tags:** the vocabulary draft `runs/archive/tags_vocabulary_draft.md` awaits the curator's review. Then the local model tags all titles, with a 10% Claude spot-check.
2. **Statistics page:** for example, practitioner framing by affiliation (corporations, the military and criminals are mostly villains; academia has more heroes than villains), trends by decade, themes.
3. **Story analysis:** `docs/theory/methodology_story_analysis.md`. Slots (including the curator's "Why do things go wrong?": power and abuse, hubris, malice, accident), story beats, clustering, typical stories per tag.
4. **Spanish version of the site:** texts have `es` fields, still pending.
5. **Curator review:** texts are all `reviewed: no`; `runs/archive/reports/curator_note_issues.md` lists 37 possible errors in the curator's own notes.
6. **Recurring keyword proposals from raters,** not adopted: immortality / life_extension, ancestry, artificial_humans, extraterrestrial_life, reanimation, memory/identity in clones.
7. **Rubric gaps** raised by raters: no affiliation value for mixed organisations (Starfleet, the Atlantis expedition, NERV); whether doctors who cure a lab-made pathogen are practitioners; the "curiosity" purpose scores neutral even when the film celebrates it.
8. **Open data questions:** *The Terror Beneath* vs "Seeds of Destruction" (title.en); *Perfect Creature* 2006 vs 2007; Spanish titles of *Dark Medicine* and *Teleios*.
9. **Code debt, after batch 2:** `code/codify.py` and `code/validate_coding.py` are pre-rules files (ruff/ty exclude list) that grew the batch-2 stages (split, practitioners, warnings, double coding). Bring them under the coding skill once no coding run is in progress (review 2026-12-21). `results/codings/` rebuilt 2026-12-22 with batch 2; `participants.csv` has `origin_end` and `origin_changed_at` (Heroes' `derived.json` was updated by hand from a re-derivation).

## Lessons

- **Keep the Mac awake during long agent runs** (`caffeinate -i`): sleep interrupted the agents once. Interrupted agents can be resumed with SendMessage; they write incrementally.
- **Reasoning effort for local dossiers:** use `"reasoning_effort": "none"`, otherwise the Qwen models spend all their tokens thinking. Evaluation keeps reasoning on.
- **LM Studio context:** if the model gets unloaded, LM Studio's automatic reload uses an 8K context and an idle timeout, and dossier and evaluation prompts then fail with HTTP 400. Load it explicitly (`lms load qwen/qwen3.6-27b -c 32768 --parallel 4`) and check `lms ps` before long runs. Only **one** process may (re)load the model: several runners that each reload it race and leave two copies loaded, one at 8K, which gets the requests. Run all Qwen work from one driver (`runs/archive/new_titles/driver/run_all.sh`).
- **Candidates before entries:** `fetch_sources.py` and `build_dossier.py` take `--candidates FILE` (and `--out-dir`), so new candidates get sources and dossiers before classification and nothing is read twice.
- **Wikimedia** throttles clients without a contact in the User-Agent (already handled in `webget.py`).
- **Few-source titles:** `build_dossier.py` shares the 75K-character budget among few sources; before, a single season page or episode guide was cut at 10K and dossiers missed endings and twists.
- **Qwen dossiers invent details when sources are thin** (plots, quotes, endings). Texts and ratings must be checked against the raw sources in `works/sources/<id>/`; agents are told so.
- **IMDb IDs:** check that the ID is the work itself and not a game, a season or a sequel (*Dune 2000*, *Trigun*).
- **zsh does not split unquoted variables:** pass ID lists with `xargs`, not `$IDS`.
