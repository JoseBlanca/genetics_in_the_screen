You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/run_x/rules/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/run_x/rules/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_x/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (2), with the tags to decide:**
- tt0674678 — Picket Fences: Cross Examination — dossier `runs/shared/run_x/dossiers/tt0674678.md`; enrichment `runs/shared/run_x/dossiers/tt0674678.enrichment.md`; facts `runs/shared/run_x/facts/facts-b01-c1/tt0674678.facts.json`; tagger `runs/shared/run_x/tags/tags-b01-c1/tt0674678.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `donor_conception`: tagger no, rule yes (basis: action 1 HA create{not_applicable; none} → FE,DM | prove (third-party source DM))
- tt2209159 — Modern Family: Aunt Mommy — dossier `runs/shared/run_x/dossiers/tt2209159.md`; enrichment `runs/shared/run_x/dossiers/tt2209159.enrichment.md`; facts `runs/shared/run_x/facts/facts-b01-c1/tt2209159.facts.json`; tagger `runs/shared/run_x/tags/tags-b01-c1/tt2209159.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `donor_conception`: tagger yes, rule no (basis: no assisted reproduction with a third-party donor)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_x/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_x/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
