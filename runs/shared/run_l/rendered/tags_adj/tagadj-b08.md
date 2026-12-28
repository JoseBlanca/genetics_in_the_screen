You are tags adjudicator tagadj-b08 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (2), with the tags to decide:**
- tt9612136 — Madha — dossier `runs/shared/run_l/dossiers/tt9612136.md`; enrichment `runs/shared/run_l/dossiers/tt9612136.enrichment.md`; facts `runs/shared/run_l/facts/facts-b16-c1/tt9612136.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt9612136.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 SC+SH create{assisted_reproduction,engineering; disease,ability} → NI,BP,SH | enhance,know; action 8 VE halt{assisted_reproduction,engineering; disease,ability} → OB | punish; action 14 AR+BP confine{none; disease} → NI | know,prove; action 15 AS use{none; disease} → NI | know)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 14 AR+BP confine{none; disease} → NI | know,prove (by_heredity); social_axis: disability_health)
- tt9663168 — The Devil Conspiracy — dossier `runs/shared/run_l/dossiers/tt9663168.md`; enrichment `runs/shared/run_l/dossiers/tt9663168.enrichment.md`; facts `runs/shared/run_l/facts/facts-b17-c1/tt9663168.facts.json`; tagger `runs/shared/run_l/tags/tags-b09-c1/tt9663168.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 9 LZ+LR+CO create{cloning; identity} → CH,JE,LA | replicate: subject JE, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_l/tags_adj/tagadj-b08/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_l/tags_adj/tagadj-b08/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
