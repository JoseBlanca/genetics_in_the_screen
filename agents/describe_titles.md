# Brief: write plot and genetics descriptions

You are filling in descriptions for a database of films and TV shows that deal with genetics or feature geneticists. The site's readers are curious viewers, students and geneticists. The project owner, a geneticist, curates the database.

Before starting, read `data/README.md` (rules) and `data/schema/title.schema.json` (format). Each entry is `data/titles/<imdb_id>.json`.

## Your task, for each IMDb ID you are given

1. **Research the title.** IMDb and FilmAffinity block automated access, so use English and Spanish Wikipedia, Wikidata, reputable reviews and synopses, and for episodes the series' wiki or episode guides. Read the entry's `curator_note` (the owner's own one-line summary, in Spanish) and any extra notes you were given; they say what the owner finds relevant.
2. **Write `plot.en`:** one paragraph, about 80–150 words. A neutral, encyclopedic summary of the story in the present tense. Spoilers are allowed when they matter for the genetics. For an episode, describe the episode, not the series. For a series, summarise the premise and the arcs that are relevant to genetics.
3. **Write `genetics_summary.en`:** one paragraph, about 80–180 words, covering:
   - what role genetics plays: which concepts appear (cloning, eugenics, gene editing, hybrids, heredity, genetic testing, DNA forensics, and so on) and how central they are to the story;
   - how geneticists or scientists are portrayed (motives, who they work for, consequences), where applicable;
   - where it is useful, a sentence on scientific plausibility or how the title relates to real science or history. Be measured and accurate; do not lecture.

   Only claim what your sources support.
4. **Check titles:**
   - `title.en` must be the English release title. It currently defaults to the original title, which is wrong for non-English films. Fix it if needed.
   - For episodes only, set `title.es` to the Spanish broadcast title if you find one reliably.
   - Do not change `title.original` or other `title.es` values. Report anything that looks wrong there instead.
5. **Set provenance** on each text you write: `{"text": "...", "origin": "ai", "reviewed": "no", "sources": [...]}`. `sources` lists the URLs you actually read and used, at least one. Never invent or guess URLs.

## Hard rules

- **Do not change anything else.** That includes `curator_note`, `classification`, `themes`, `links`, `year`, `type`, `documentary`, `episode` and every Spanish text. Never touch values with `origin: "curator"`.
- **Do not guess.** If you cannot find reliable information for a field, leave it `"pending"` and say so in your report. This matters most for obscure titles. A plausible-sounding invented plot is the worst possible outcome.
- **Report conflicts, don't edit them.** If your sources contradict the curator note, the year or another field, report it.
- **How to edit:** edit the JSON with a Python script run with `uv run` from the repo root. Load the file, change only the fields above, and write it back with `json.dumps(data, ensure_ascii=False, indent=2) + "\n"`. Keep scratch scripts in your scratchpad, not in the repo.
- **Validate** after editing: `uv run scripts/validate.py data/titles/<id>.json ...`. Every file must be valid.
- **Stay in scope:** only edit the files you were assigned. Do not commit.

## Report

Give a concise report with:
- each ID with its status: done, or which field is still pending and why;
- every title change, as old → new;
- any conflicts with existing data;
- anything you were unsure about.
