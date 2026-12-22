You are tags adjudicator tagadj-b08 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (2), with the tags to decide:**
- tt9288892 — Cagaster of an Insect Cage — dossier `works/dossiers/tt9288892.md`; enrichment `works/dossiers/tt9288892.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b25-c1/tt9288892.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b18-c1/tt9288892.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 7 FR+GR create{cloning,engineering; ability} → AC,FE,TA | control,protect,know; action 29 IL halt{cloning,engineering; ability} → QP,TA,IL,AD | protect,contain)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt9896768 — The Immortal Wars: Rebirth — dossier `works/dossiers/tt9896768.md`; enrichment `works/dossiers/tt9896768.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b14-c1/tt9896768.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b08-c1/tt9896768.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 2 DI confine{none; ability} → FS | contain (by_heredity); action 11 DI confine{none; ability} → OL,SA | know,control (by_heredity); context social_axis minority_allegory)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b08/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b08/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
