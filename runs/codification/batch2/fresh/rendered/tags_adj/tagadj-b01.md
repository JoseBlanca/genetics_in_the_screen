You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (2), with the tags to decide:**
- tt0078087 — Piranha — dossier `works/dossiers/tt0078087.md`; enrichment `works/dossiers/tt0078087.enrichment.md`; facts `runs/codification/batch2/fresh/facts/facts-b01-c1/tt0078087.facts.json`; tagger `runs/codification/batch2/fresh/tags/tags-b01-c1/tt0078087.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt3560430 — Cordon — dossier `works/dossiers/tt3560430.md`; enrichment `works/dossiers/tt3560430.enrichment.md`; facts `runs/codification/batch2/fresh/facts/facts-b02-c1/tt3560430.facts.json`; tagger `runs/codification/batch2/fresh/tags/tags-b02-c1/tt3560430.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `hereditary_disease`: tagger no, rule yes (basis: action 16 TP use{not_stated; disease} → TY | know,heal)
    - `gene_therapy`: tagger no, rule yes (basis: action 24 ST+TP care{biologic; disease} → PU | heal,contain)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/fresh/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/fresh/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
