# Audience, budget and production data (raw)

Collected by `uv run code/collect_success.py STEP` (steps: imdb, wikidata, infobox, viewers,
pageviews). Values are kept as each source gives them; nothing here is cleaned, converted or
written into the entries. A missing value is never left empty:

- `not_found`: the source has nothing for this field
- `no_item`: the title has no Wikidata item
- `no_article`: there is no Wikipedia article in that language
- `network_error` / `http_error_<code>` (page views only): the request still failed after
  retries; re-running `pageviews` fetches only these, since every other answer is cached

A missing budget is informative, because unreported budgets are mostly small productions.

| File | Source | Unit | Contents |
|---|---|---|---|
| `imdb_ratings.tsv` | IMDb non-commercial datasets (`title.ratings.tsv.gz`, date in `dataset_date`) | one row per title (episodes included) | average rating and number of votes |
| `wikidata.json` | Wikidata items carrying the title's IMDb ID (P345); retrieval date at the top | one key per title; a list, since a few IMDb IDs sit on more than one item | number and titles of Wikipedia articles (sitelinks); budget (P2130) and box office (P2142) with currency and qualifiers (date, place); production company, distributor, original broadcaster, distribution format, country of origin, publication dates with place, number of episodes and seasons; TMDb and FilmAffinity IDs |
| `wikipedia_infobox.tsv` | English (`budget`, `gross`) and Spanish (`presupuesto`, `recaudación`) Wikipedia infoboxes | one row per title, language and field | the value as plain text (`value_text`) and as written on Wikipedia (`value_wikitext`), so footnotes, ranges and currencies such as "6.2 crore" are kept |
| `tv_viewers.tsv` | Viewers column of English Wikipedia episode tables (series article, "List of … episodes" and season pages) | one row per episode of every series in the database, not only our episodes | season, episode number, air date and viewers. `table_country` and `table_viewers_header` say what the figure is: usually US viewers in millions (Nielsen), sometimes UK (BARB) or households or a rating/share |
| `pageviews.tsv` | Wikimedia pageviews API, user agents only, all Wikipedia languages | one row per article and month, July 2015 to the last full month | views |

## Notes on the TV viewers

- `our_episode_imdb_id` links a row to one of our episodes. `match_method` says how it was
  matched: by the in-season number in the table (`episode_number`), or, when the table has none
  (e.g. *Blake's 7*), by the row's position in its season (`position_in_season`).
- The season is taken from the page title or the nearest section heading. For *Doctor Who (1963)*
  the rows come from the modern series' pages ("Doctor Who series N"), not from the classic
  seasons: they are not viewers of the 1963 series.
- 234 of the 578 series (ours plus the parents of our episodes) have viewer figures, and 294 of
  our 693 episodes are matched. Most of the rest are older or non-US series whose Wikipedia
  tables carry no viewers.

## Not collected

- **FilmAffinity votes:** not collected, by decision. FilmAffinity refuses automated requests
  (HTTP 403), collecting 847 pages by hand isn't practical, and IMDb votes already cover almost
  every title.
- **TMDb budget, revenue and popularity:** this needs an API key. `wikidata.json` already holds
  the TMDb IDs for the titles that have one.
