You are an enrichment agent for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. New today (curator's rulings 13–15 under "Dossier enrichment" in `docs/rulings.md`): there is no cap on episode dossiers; in a series with a genetic premise every episode gets one; in other series an episode gets one when a genetic act or claim drives at least one scene, and a single line only earns a mention in the table.

The series Dark Angel (tt0204993) is already enriched: `works/dossiers/tt0204993.enrichment.md` and the episode dossiers its table lists in `works/dossiers/episodes/`. Notes and questions of the agent that did it: `runs/codification/trial100/enrich/enri-p2-b16-c1/feedback.md`.

Your task: The premise is genetic: write a dossier for every episode now listed "no dossier yet" (about 17), including Shorties in Love and Some Assembly Required, except compilations, recaps and specials. Then update the series file's table (and the arc paragraphs or quotes where the new episodes add something). Do not rewrite the existing episode dossiers. Use `uv run code/enrich_context.py tt0204993 --episodes`, `uv run code/subtitle_corpus.py get <episode ids>`, and the pages already saved in `works/sources/`. Many subtitle files of this series are filed under the wrong episode: check each one as the brief says.

This is many episodes: split them among helper agents (forks), five to ten each, and check their quotes and labels yourself.

Notes in `runs/codification/trial100/enrich/followup-p2/dark_angel/feedback.md` (what you wrote, minutes, problems, "Questions for the curator"). Helper files only in `runs/codification/trial100/enrich/followup-p2/dark_angel/scratch/`. Never commit. End with a short report.
