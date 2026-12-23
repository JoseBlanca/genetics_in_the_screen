# Brief for the plot-fields coders

You add three short fields to works whose facts are already coded. Project folder:
/Users/jose/analyses/film_and_genetics; run Python with `uv run`.

Read first `runs/plots/sequences/plot_fields.md` (the rules, with two examples done). Then, for each work:

1. Read `works/dossiers/<imdb_id>.md`, and `works/dossiers/<imdb_id>.enrichment.md` if it exists. Decide what the
   story is before you open the facts: whom it turns on, and its three to five turns.
2. Read `works/codings/<imdb_id>/facts.json` (only that file of the folder): its participants and actions.
3. Write `<imdb_id>.json` in your folder, in the format of `plot_fields.md`. `entries` has one entry, with `unit`
   `not_applicable`, unless the facts have `units`.

- `turning_points` are listed in the order of the story. An action with `placed_after` stands right after the
  action whose `order` it names (0: before all), whatever its own number.
- Choose the actions that match the turns you saw in step 1. Do not choose one only because it is there.
- `missing_turns`: only turns that no action and no outcome records. Never invent one the dossier does not state.
- `doubts`: one sentence for each choice that could well have gone another way; an empty list if none.
- Use the dossier, not your memory of the work. Never change the facts, even when you find a mistake: say it in `doubts`.

**Stay blind.** Open no other file in `runs/`, `works/codings/`, `works/entries/`, `results/`, `docs/`, `code/` or the
memory folder, except your own folder and `runs/plots/sequences/check_fields.py`. Do not browse the web. Do not start other agents.
Never commit. Write only in your own folder.

When done, run `uv run runs/plots/sequences/check_fields.py <your folder>` from the project folder and fix what it reports.

Final reply, in six lines at most: that the files are complete and pass the check, the works where the choice was
hard, and the rules that gave most trouble. Do not list the codings.
