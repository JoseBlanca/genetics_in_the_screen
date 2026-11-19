# Title database

One JSON file per film, series or episode in `titles/`, named `<imdb_id>.json`.
The JSON directory is the single source of truth; the TSV in `source_data/` is historical.
The contract is [`schema/title.schema.json`](schema/title.schema.json). Validate with:

    uv run scripts/validate.py              # all files
    uv run scripts/validate.py FILE ...     # specific files

## Rules

- **All downloads go through [`scripts/webget.py`](../scripts/webget.py)** (`get()` / `get_text()` from Python, or `uv run scripts/webget.py URL` from the command line). It is polite (spaced requests, Retry-After, project contact in the User-Agent) and caches every successful response in `data/cache/http/` (git-ignored), so nothing is downloaded twice.

- **All edits go through [`scripts/update_entry.py`](../scripts/update_entry.py)** (command line with a patch file, or `update_entry()` from Python). It locks the entry, re-reads it, changes only the named fields, protects curator and reviewed values, validates, and writes atomically, so several agents can work in parallel. Never write the JSON files directly.

- **Key**: the IMDb ID. For a single episode, use the episode's own ID, not the series ID.
- **No nulls.** A value that may be missing is a sentinel string or an object, never `null` or bare text:
  - `"pending"`: not written or looked up yet.
  - `"not_classified"`: a classification nobody has made yet.
  - `"not_applicable"`: makes no sense for this entry (e.g. `episode` on a film, `geneticist_intent` when there is no geneticist, a FilmAffinity link for a title that is not on FilmAffinity).
- **Provenance on every value.** Each text and each classification records:
  - `origin`: `curator` (written by the project owner) or `ai`;
  - `reviewed`: `yes` or `no` (AI output starts at `no`; only the curator sets `yes`);
  - texts also carry `sources`: the URLs the text is based on.
- **Texts are localized** (`en`, `es`). We are working in English first; `es` stays `"pending"` unless it already exists.
- **Never overwrite curator content** (`origin: "curator"`). AI agents only fill `"pending"` / `"not_classified"` values or replace their own unreviewed (`origin: "ai"`, `reviewed: "no"`) values.
- **`plot`** is one paragraph summarising the plot. **`genetics_summary`** is one paragraph on the role of genetics and geneticists in the title. If reliable information is not found, leave the field `"pending"` rather than guess.
- **`evaluation`** and **`themes`** follow agents/evaluate_titles.md (fixed vocabularies); `curator_rating` archives the curator's original ratings.
