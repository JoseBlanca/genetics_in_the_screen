You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_o/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (3), with the tags to decide:**
- tt0102545 — No Telling — dossier `runs/shared/run_o/dossiers/tt0102545.md`; enrichment `runs/shared/run_o/dossiers/tt0102545.enrichment.md`; facts `runs/shared/run_o/facts/facts-b01-c1/tt0102545.facts.json`; tagger `runs/shared/run_o/tags/tags-b01-c1/tt0102545.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 12 GE use{not_applicable; none} → CH,CA,FR,KT | know,heal: subject FR, consent not_applicable, harmed)
- tt0612018 — Alpha Male — dossier `runs/shared/run_o/dossiers/tt0612018.md`; enrichment `runs/shared/run_o/dossiers/tt0612018.enrichment.md`; facts `runs/shared/run_o/facts/facts-b02-c1/tt0612018.facts.json`; tagger `runs/shared/run_o/tags/tags-b01-c1/tt0612018.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 RE use{not_applicable; none} → BB | know: subject BB, consent not_applicable, harmed)
- tt8411144 — Kaappaan — dossier `runs/shared/run_o/dossiers/tt8411144.md`; enrichment `runs/shared/run_o/dossiers/tt8411144.enrichment.md`; facts `runs/shared/run_o/facts/facts-b02-c1/tt8411144.facts.json`; tagger `runs/shared/run_o/tags/tags-b01-c1/tt8411144.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 11 RN discover{molecular_test; identity} → RJ,KB | identify)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_o/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_o/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
