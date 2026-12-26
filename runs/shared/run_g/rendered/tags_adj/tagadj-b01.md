You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_g/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (2), with the tags to decide:**
- tt0033750 — I accuse — dossier `runs/shared/run_g/dossiers/tt0033750.md`; enrichment `runs/shared/run_g/dossiers/tt0033750.enrichment.md`; facts `runs/shared/run_g/facts/facts-b01-c1/tt0033750.facts.json`; tagger `runs/shared/run_g/tags/tags-b01-c1/tt0033750.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 8 TH+BU+HO use{not_applicable; none} → MO | know: subject MO, consent no_one, harmed)
- tt1280501 — The Necessities of Life — dossier `runs/shared/run_g/dossiers/tt1280501.md`; enrichment `runs/shared/run_g/dossiers/tt1280501.enrichment.md`; facts `runs/shared/run_g/facts/facts-b01-c1/tt1280501.facts.json`; tagger `runs/shared/run_g/tags/tags-b01-c1/tt1280501.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_g/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_g/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
