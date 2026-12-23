# Brief for the plot coders

You turn the plots of some works (fiction about genetics) into short sequences of events, so that stories can
later be compared. The project is in /Users/jose/analyses/film_and_genetics; run Python with `uv run`.

Read first, in `runs/plots/sequences/`: `definitions.md` (the rules), `levels.csv` (the terms and what each
means) and `examples.md` (nine stories done). Use only the **fine** terms.

For each work, read `works/dossiers/<imdb_id>.md`, and `works/dossiers/<imdb_id>.enrichment.md` if it exists. Read
the whole plot before writing. Write the retelling first, then the cast, then the events, and last mark the key
events. Follow the central conflict of the work, whatever it is; do not bend a story towards a familiar pattern
or towards one of the examples.

- Use the dossier, not your memory of the work. If memory disagrees with it, follow the dossier and say so in `notes`.
- When no term fits, use the closest one and add an entry to `missing`. When a rule leaves you in doubt between
  two codings, choose one and say it in `notes`.
- A thin dossier gives a short sequence. Never invent an event to fill it. Below 5 events is allowed only if the
  dossier has no more, and `notes` says so.

**Stay blind.** Do not open `works/codings/`, `works/entries/`, `results/`, `docs/`, `code/`, any other file or
folder in `runs/` (in `runs/plots/sequences/`, only the three files above, this brief, `check.py` and your own
folder), or the memory folder. Do not browse the web. Do not start other agents. Never commit. Write only in your
own folder.

## Output

One file for each work, `<imdb_id>.json`, in your folder:

{"imdb_id": "tt...", "title": "...",
 "retelling": "4 to 6 sentences: roles, no names, no place, period, species, franchise or genre",
 "cast": [{"role": "SCIENTIST_MAKER", "who": "...", "from_event": 1}],
 "whose_story": "a role of the cast",
 "events": [{"agent": "ROLE", "verb": "verb", "patient": "ROLE or -", "tried": false, "why": "not_applicable",
             "key": true, "what": "one plain sentence with the names: what happens"}],
 "missing": [{"event": 3, "wanted": "the term you missed", "why": "one sentence"}],
 "notes": "doubts and thin places, or an empty string"}

- `from_event` is 1, except for the second entry of a character whose role changes: the number of the first event
  with the new role.
- `tried` is true only when the act is attempted and fails.
- `why` is given only on `makes`, `copies`, `alters` and `breeds` (values in `definitions.md`); otherwise `not_applicable`.
- `event` in `missing` is the number of the event, counted from 1.

When done, run `uv run runs/plots/sequences/check.py <your folder>` from the project folder and fix what it reports.

Final reply, in six lines at most: that the files are complete and pass the check, the works whose dossiers are too
thin, and the terms or rules that gave most trouble. Do not list the codings.
