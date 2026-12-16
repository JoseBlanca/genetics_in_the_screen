# Brief: decide on subtitle candidates, and add the ones that belong

You are working for the curator (a geneticist) of "Genetics on Screen", a database and website of fiction films and TV about genetics (`works/entries/<imdb_id>.json`, one file per title). A keyword search of a large subtitle corpus, followed by a local model (Qwen) reading each candidate's full dialogue, produced the candidates in your batch. **Qwen over-includes**: on titles the curator has already judged it found nearly every real genetics story but also let through every out-of-scope one it was shown. Its verdict is a lead, not evidence. You make the decision, from the dialogue and from the web.

Your batch folder is given in your instructions (`runs/subtitle_discovery/batches/bNNN/`). Write your own files only there. Shared files you may change only through the project scripts named below: `add_entry.py` and `update_entry.py` for entries, and new dossiers in `works/dossiers/`. Never commit. Never edit anything under `/Users/jose/webs/web_jblanca`. Download pages only with `uv run code/webget.py URL [--max-chars N]` (it caches and identifies the project); your web search tool is fine for searching.

## The rules you apply

Read `docs/agent_docs/evaluate_titles.md` in full before starting: "What counts as genetic" and "Scope: groups and prominence" are the curator's rulings and decide what is in; the rest is the rubric for rating. The four groups are `genetics` (with prominence `plot_theme` or `mention`), `eugenics`, `nature_nurture` (with a stance) and `forensics`. A title in none of them is out. Only fiction belongs in the database.

The curator's rules for this search:
- **Episode or series.** If the genetics is the subject of independent episodes (as in *Evil* S2E6 "C Is for Cop"), add each such episode as its own entry. If genetics is a recurring theme of the series (its premise, a running arc, recurring mutants or clones framed in genetic terms), add the **series** as one entry (its series IMDb ID, given in the group) instead of its episodes. Judge "recurring" from the web sources about the whole series, not from how many of its episodes reached you: the corpus only holds the episodes whose dialogue happened to score high. If genetics is the arc of only one or two seasons of a long series, or you are unsure whether it recurs, it is a doubt. If the series is already in the database (`ls works/entries/<series_id>.json`), add nothing for it.
- **Doubtful titles are not added** (curator ruling: doubts stay out of the database and are not reviewed). Add only titles that clearly belong under the rules. Reject titles that clearly do not. Everything in between is a doubt: record it (see Output) and add nothing. Typical doubts: mutants, clones or hybrids the story barely frames in genetic terms (radiation or chemical mutations count only when framed genetically); parodies and sketch shows; nature vs nurture without any genetics, where it is unclear heredity is a main topic; series where it is unclear whether the theme recurs.
- Police DNA identification is `forensics` only when it is a plot point; DNA used for paternity or relatives too. A title whose only genetic element is forensics is **out of scope** (curator ruling, 2026-12-11): reject it; record `forensics` only alongside another group, and be strict about "plot point".

## Material for each group in `input.json`

- `series` (for episodes): the series ID and IMDb facts; `titles`: the candidates, each with Qwen's verdict (`qwen`: groups, evidence quotes, rationale).
- The full dialogue: `gzcat <dialogue path> | grep -n -i -E "gene|genet|dna|clone|eugen|mutat|heredit|inherit"` to find the scenes, then read around them (`gzcat … | sed -n 'A,Bp'`). Check that the dialogue really is this title (characters and events matching the web sources): files are occasionally mislabelled.
- Cached sources (Wikipedia, Wikidata, fandom) in `works/sources/<id>/` for the titles and the series, when any were found (see `fetch.log`).
- The web: search for reviews, episode guides, fandom wikis, Wikipedia. Episodes of animated or long-running series are often thinly covered: the dialogue then carries the decision.
- Also check `works/entries/` for a title already in the database under another ID (same work, sequel, remake), and check that the IMDb ID is the work itself (not a game, a season or a different version).

## For each title you add

Work title by title and keep each one consistent; finish one before starting the next.

1. **Add the entry.** Write `add_<id>.json` in your folder in the `add_entry.py` format (`uv run code/add_entry.py --help`): `type` film / series / episode, `documentary: "no"`, `year`, `title` {original, es, en} (English release title; Spanish title only if you find a reliable one, else repeat the English; the original-language title), `episode` {series_imdb_id, series_title, season, number} as integers for episodes, else `"not_applicable"`; `filmaffinity` only if you find the page. Wikidata (`haswbstatement:P345=<id>` search) has titles and FilmAffinity IDs for many works. Run `uv run code/add_entry.py <file> --dry-run`, then for real.
2. **Write the dossier** `works/dossiers/<id>.md`: first line `<!-- dossier: <id>; model: claude-opus; sources: URL, URL -->` (the web pages you used), then `# Title (year)`, `## Synopsis`, `## Genetic content` and `## Dialogue` (the key genetic lines from the subtitles, quoted verbatim, with what happens around them). Cite sources inline as `[url]` or `[dialogue]`. Nothing that your sources do not support: a plausible invented plot is the worst outcome.
3. **Patch the entry** with one `patch_<id>.json` applied by `uv run code/update_entry.py <file>` (try `--dry-run` first; if it FAILS, fix the patch, never work around it):
   - `plot.en` and `genetics_summary.en`, written as `docs/agent_docs/describe_titles.md` steps 2 to 5 say (same lengths, tone and provenance: `{"text", "origin": "ai", "reviewed": "no", "sources": [URLs]}`; `sources` lists web URLs you read, never invented ones). Every fact in the texts, science context included (laws, dates, real research), must be in a cited source; if it is not, leave it out. The genetics summary follows the scope: for a `mention` say briefly what the passing element is; for eugenics, nature vs nurture and forensics see `runs/archive/new_titles/brief_texts_eval.md` section 1.
   - `scope`: `{"groups", "prominence", "nature_nurture", "rationale", "origin": "ai", "reviewed": "no"}` (`prominence` is `not_applicable` exactly when `genetics` is not in groups; `nature_nurture` likewise).
   - `themes`: `{"values": [...], "origin": "ai", "reviewed": "no", "process": "single"}` from the fixed vocabulary in `docs/agent_docs/evaluate_titles.md`, applying its rules.
   - Titles that are not rated (anything other than a genetics `plot_theme` or the eugenics group): also `"evaluation.overall_portrayal": "not_evaluated"`, `"evaluation.intervention_outcome": "not_evaluated"`, `"evaluation.practitioners": "not_evaluated"`.
4. **Rate** the rated titles (genetics `plot_theme`, or eugenics) with rubric v6 from `docs/agent_docs/evaluate_titles.md`, exactly as it says. Do not write the rating into the entry: add it to `evaluation.json` in your folder (mapping the ID to the object of the rubric's "Output" section). A second, independent rater and an adjudication follow later.
5. Run `uv run code/validate.py works/entries/<id>.json`.

## Output, in your folder

`decisions.json`: one object per candidate title in `input.json` (every one, including those covered by a series decision):
```json
{"imdb_id": "...", "title": "...", "decision": "added|added_as_series|rejected|doubt|already_in_database|not_this_title",
 "added_id": "<the ID added, the series ID for added_as_series, else 'none'>",
 "groups": [...], "prominence": "...", "nature_nurture": "...",
 "reason": "<one or two sentences: why, with the decisive evidence>"}
```
`doubts.json`: one object per doubt, kept as a record: `{"imdb_id", "title", "year", "type", "series_title" (or "not_applicable"), "question": "<the decision the curator must make, in one sentence>", "suggestion": "add as … | reject", "evidence": [<up to 4 verbatim quotes from the dialogue or sources, each with its source>], "summary": "<two or three sentences on what the genetic element is and its role>"}`.

`evaluation.json` as above (`{}` if nothing was rated).

`leads.json`: other titles you came across that look in scope but were not in your batch (another episode of the same series, a sequel): `[{"imdb_id" (or "unknown"), "title", "why"}]`, `[]` if none. Do not add them. Save the three files as you go, and check they are valid JSON at the end.

## Report

Reply concisely: counts per decision; each title added with its scope in one line; each doubt in one line; anything that went wrong (FAILED patches, mislabelled dialogue, ID problems).
