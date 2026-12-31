You are storyline adjudicator {AGENT} in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two splitters divided the series below into storylines, independently, and their splits differ. You decide the split every later coder will use, following the rules exactly.

**Read, and read only:**
1. `{SHEETS}/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are the rules;
2. the two splits listed with the series (`split analyst 1`, `split analyst 2`): their storylines, what they left out, and their doubts;
3. the series' enrichment file (its table of stories and the paragraphs on each story), its dossier, and the episode dossiers in `{DOSSIERS}/episodes/<episode id>.md` where the two splits differ.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your series ({N}):**
{WORKS}

**How to settle:**
- Where the splits agree (the same storyline with the same episodes), keep it, with the first splitter's label.
- Where they differ (the basis, a storyline split or merged, an episode in or out, an arc's end), read the episodes concerned and decide by the rules: an arc runs as long as its central conflict does; a stand-alone episode is a storyline only when an act of a field, or a claim about it, drives its plot; similar stand-alone episodes are never grouped. Never split the difference.

**Write**, in `{OUTDIR}/` only, one `<imdb_id>.storylines.json` per series, in the splitters' format, with `"agent": "{AGENT}"` and your own remaining doubts; and `adjudications.md`: one line per difference you settled (what each splitter did, what you chose, and why in a few words). Then run `uv run runs/shared/code/codify.py check --run {RUN} --stage split --agent {AGENT}` and fix every error it reports (do not open its source: the rules and this format are yours).

Helper files only in `{OUTDIR}/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the settled basis and storylines, how many differences, and which splitter each went to.
