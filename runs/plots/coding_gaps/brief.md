# Brief: why the coding misses plot events

Project: /Users/jose/analyses/film_and_genetics (database of fiction about genetics). Each work has a
"facts" coding (`works/codings/<imdb_id>/facts.json`): participants with traits, and actions (agent, act,
patients, outcomes, success...), made by coder agents following `docs/agent_docs/sheets/facts.md` and
`facts_format.md` (with `facts_notes.md` and `facts_appendix_examples.md`). Separately, reading agents
marked 24 plot moves in each story from the dossiers (definitions: `runs/plots/reading/definitions.md`).
A rule script looks for the same moves in the facts coding and misses many of the readers' "yes" marks.
We want to know why, to decide whether the coder sheets should change. You change nothing in the
sheets or codings.

Read the facts sheet and its format first, then the definitions. Then do the cases of your group in
`runs/plots/coding_gaps/cases.json`. For each case:

1. Find the reader's reason: in "reader_file" (a JSON list, or for `overrides.json` one entry per story),
   the story by imdb_id and story, the move's "why".
2. Look for the event in `works/codings/<imdb_id>/facts.json` (for a series, the storyline's unit: the
   `units` of the coding). Check the dossier (`works/dossiers/<imdb_id>.md`, `.enrichment.md`, episode
   dossiers in `works/dossiers/episodes/`) if you need the plot.
3. Classify the miss as one of:
   - `coded`: the facts hold the event clearly; a rule could find it (name the action `order` and the
     slots and values that carry it);
   - `coded_unclear`: the facts hold it, but in a form a rule cannot tell apart from other events (say
     what is missing: a value, a slot, a link between actions);
   - `coder_missed`: not coded, though the sheet as written asks for it (quote the sheet's rule);
   - `sheet_gap`: not coded because the sheet has no place for it, or tells coders to leave it out
     (say what the sheet would need);
   - `reader_doubtful`: the reader's "yes" looks wrong or stretched (say why).

Do NOT open `results/` or `code/`. Don't browse the web. Don't commit. Write only in your own folder.

Write `gaps.json` in your folder: a list, one object per case: {"move", "imdb_id", "story", "class",
"evidence": "<one or two sentences, with action orders or a quote>", "sheet_change": "<for coded_unclear
and sheet_gap, the smallest change to the sheet that would let a rule find it; else empty>"}. Check with
Python that the file parses and has every case of your group.

Final reply, at most fifteen lines: the count per class, and the sheet changes that recur (with how many
cases each would fix).
