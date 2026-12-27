You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_k/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt11212786 — Maggots — dossier `runs/shared/run_k/dossiers/tt11212786.md`; enrichment `runs/shared/run_k/dossiers/tt11212786.enrichment.md`; facts `runs/shared/run_k/facts/facts-b13-c1/tt11212786.facts.json`; tagger `runs/shared/run_k/tags/tags-b07-c1/tt11212786.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 1 ST create{assisted_reproduction; whole_genome} → FS,ST | know: subject ST, consent not_applicable, harmed)
- tt1436562 — Rio — dossier `runs/shared/run_k/dossiers/tt1436562.md`; enrichment `runs/shared/run_k/dossiers/tt1436562.enrichment.md`; facts `runs/shared/run_k/facts/facts-b14-c1/tt1436562.facts.json`; tagger `runs/shared/run_k/tags/tags-b07-c1/tt1436562.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether a bird raised as a pet has flight in its nature')
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 TU use{not_applicable; none} → BL,KF | prove,know: subject BL, consent not_applicable)
- tt2070471 — Instinct — dossier `runs/shared/run_k/dossiers/tt2070471.md`; enrichment `runs/shared/run_k/dossiers/tt2070471.enrichment.md`; facts `runs/shared/run_k/facts/facts-b16-c1/tt2070471.facts.json`; tagger `runs/shared/run_k/tags/tags-b08-c1/tt2070471.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dna_identification`: tagger no, rule yes (basis: action 9 MA discover{molecular_test; ancestry} → PT,KW | identify; action 10 MA reveal{molecular_test; ancestry} → TA,KW | inform,protect)
- tt21065316 — Jurassic Domination — dossier `runs/shared/run_k/dossiers/tt21065316.md`; enrichment `runs/shared/run_k/dossiers/tt21065316.enrichment.md`; facts `runs/shared/run_k/facts/facts-b16-c1/tt21065316.facts.json`; tagger `runs/shared/run_k/tags/tags-b08-c1/tt21065316.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 5 not_stated use{none; ability} → A1 | know,weapon: subject A1, consent no_one, harmed)
- tt31113157 — Tell Me Why These Things Are So Beautiful — dossier `runs/shared/run_k/dossiers/tt31113157.md`; enrichment `runs/shared/run_k/dossiers/tt31113157.enrichment.md`; facts `runs/shared/run_k/facts/facts-b18-c1/tt31113157.facts.json`; tagger `runs/shared/run_k/tags/tags-b09-c1/tt31113157.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 7 MV use{not_applicable; none} → LY | know: subject LY, consent not_stated)
- tt3296870 — Time Collectors — dossier `runs/shared/run_k/dossiers/tt3296870.md`; enrichment `runs/shared/run_k/dossiers/tt3296870.enrichment.md`; facts `runs/shared/run_k/facts/facts-b18-c1/tt3296870.facts.json`; tagger `runs/shared/run_k/tags/tags-b09-c1/tt3296870.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt5580688 — Hoax — dossier `runs/shared/run_k/dossiers/tt5580688.md`; enrichment `runs/shared/run_k/dossiers/tt5580688.enrichment.md`; facts `runs/shared/run_k/facts/facts-b19-c1/tt5580688.facts.json`; tagger `runs/shared/run_k/tags/tags-b10-c1/tt5580688.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 5 PE use{not_applicable; none} → BF | know,prove: subject BF, consent not_applicable)
- tt6348138 — Missing Link — dossier `runs/shared/run_k/dossiers/tt6348138.md`; enrichment `runs/shared/run_k/dossiers/tt6348138.enrichment.md`; facts `runs/shared/run_k/facts/facts-b19-c1/tt6348138.facts.json`; tagger `runs/shared/run_k/tags/tags-b10-c1/tt6348138.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt8327492 — Tito and the Birds — dossier `runs/shared/run_k/dossiers/tt8327492.md`; enrichment `runs/shared/run_k/dossiers/tt8327492.enrichment.md`; facts `runs/shared/run_k/facts/facts-b20-c1/tt8327492.facts.json`; tagger `runs/shared/run_k/tags/tags-b10-c1/tt8327492.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 RU use{not_applicable; none} → PI,TI,RU | know: subject TI, consent not_stated, harmed; action 2 RU use{not_applicable; none} → PI,TI,RU | know: subject RU, consent agreed, harmed; action 4 TI+SA+BU use{not_applicable; none} → PI,TI | prove,know: subject TI, consent agreed, harmed; action 15 TI+SA+TE care{not_applicable; none} → BU,PI | heal,prove,know: subject BU, consent not_stated)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 RU use{not_applicable; none} → PI,TI,RU | know: subject PI, consent not_applicable; action 4 TI+SA+BU use{not_applicable; none} → PI,TI | prove,know: subject PI, consent not_applicable; action 15 TI+SA+TE care{not_applicable; none} → BU,PI | heal,prove,know: subject PI, consent no_one)
- tt8610126 — Drowning in Money — dossier `runs/shared/run_k/dossiers/tt8610126.md`; enrichment `runs/shared/run_k/dossiers/tt8610126.enrichment.md`; facts `runs/shared/run_k/facts/facts-b20-c1/tt8610126.facts.json`; tagger `runs/shared/run_k/tags/tags-b10-c1/tt8610126.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `animal_experimentation`: tagger no, rule yes (basis: action 4 HA use{not_applicable; none} → RB | know,identify: subject RB, consent not_applicable)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_k/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_k/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
