You are the consistency reviser {AGENT} in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Twenty-two revisers brought the fact codings of 98 works into line with new rules, each on their own works. They did not draw the line at the same place. You read all their decisions on **rule {RULE}** and apply one standard to all of them.

**Read, and read only:** `docs/agent_docs/sheets/facts.md` and `facts_format.md`; `{LIST}` (every decision on this rule, with its action or participant and the reason given) ; for a case you doubt, that work's revised coding (path in the list), dossier and enrichment (`works/dossiers/<id>.md`, `<id>.enrichment.md`) and the episode dossiers in `works/dossiers/episodes/` it names. Nothing else: no `works/entries/`, `works/codings/`, `docs/rulings.md`, `results/`, nothing in `runs/` but the files named and your own folder `{OUTDIR}/`. No web, no other agents. `docs/HANDOFF.md` does not apply to you.

{STANDARD}

Judge every decision in the list, and for each candidate marked "not changed" decide too. Check the source whenever the quoted reason does not by itself settle it.

**Write** in `{OUTDIR}/` only: `verdicts.json`, a list with one item per decision and per candidate: `{"imdb_id", "where": "action N" | "participant XX", "verdict": "keep" | "undo" | "add" | "change", "to": "<the new value for add and change, else \"\">", "reason": "<one sentence with the source's words>"}`; and `notes.md`: the borderline types (under 300 words). Do not edit the codings: the session applies your verdicts. Never commit.

**Final message,** under 150 words: the counts by verdict, and the types of case you found hardest.
