You are tags adjudicator tagadj-b09 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (3), with the tags to decide:**
- tt8806524 — Star Trek: Picard — dossier `works/dossiers/tt8806524.md`; enrichment `works/dossiers/tt8806524.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b32-c1/tt8806524.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b24-c1/tt8806524.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 55 PI confine{none; none} → JK | contain,protect (by_heredity); context social_axis minority_allegory)
    - `dna_identification`: tagger no, rule yes (basis: action 45 BV+OK discover{molecular_test; identity,whole_genome} → CH,KC | know,protect)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt8880894 — Living with Yourself — dossier `works/dossiers/tt8880894.md`; enrichment `works/dossiers/tt8880894.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b31-c1/tt8880894.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b23-c1/tt8880894.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what makes the better Miles: rebuilt DNA, or not having been worn down by the years')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 9 MI reject{none; identity} → NM | preserve (by_heredity); action 12 KA reject{none; identity} → NM | protect (by_heredity); action 19 KA reject{none; identity} → NM | preserve (by_heredity); action 21 WE+FD confine{none; identity} → MI | identify,know (by_heredity))
- tt9021332 — When You Take an Unexpected Path — dossier `works/dossiers/tt9021332.md`; enrichment `works/dossiers/tt9021332.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b14-c1/tt9021332.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt9021332.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is Gari's disability in his genes or from his birth?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 DO discover{molecular_test; disease,sex} → FE,MA,K2 | know; action 7 DO reveal{molecular_test; disease,sex} → MA,K2 | inform; action 9 MA reveal{molecular_test; disease,sex} → GA,K2 | inform; action 10 GA accept{none; disease} → FE | bond)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b09/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b09/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
