You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_i/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0102848 — Scanners II: The New Order — dossier `runs/shared/run_i/dossiers/tt0102848.md`; enrichment `runs/shared/run_i/dossiers/tt0102848.enrichment.md`; facts `runs/shared/run_i/facts/facts-b05-c1/tt0102848.facts.json`; tagger `runs/shared/run_i/tags/tags-b03-c1/tt0102848.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether those born scanners are by nature a danger')
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0106421 — Black Jack: The Movie — dossier `runs/shared/run_i/dossiers/tt0106421.md`; enrichment `runs/shared/run_i/dossiers/tt0106421.enrichment.md`; facts `runs/shared/run_i/facts/facts-b05-c1/tt0106421.facts.json`; tagger `runs/shared/run_i/tags/tags-b03-c1/tt0106421.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 RC create{assisted_reproduction,selection; not_stated} → JO,KC | shape_heredity; action 1 RC create{assisted_reproduction,selection; not_stated} → JO,KC | shape_heredity (selection for a population); action 2 CB raise{upbringing,selection; not_stated} → JO,KC | identify,acquire (selection for a population))
    - `predictive_testing`: tagger no, rule yes (basis: action 1 RC create{assisted_reproduction,selection; not_stated} → JO,KC | shape_heredity (selection))
- tt0116768 — Kids in the Hall: Brain Candy — dossier `runs/shared/run_i/dossiers/tt0116768.md`; enrichment `runs/shared/run_i/dossiers/tt0116768.enrichment.md`; facts `runs/shared/run_i/facts/facts-b06-c1/tt0116768.facts.json`; tagger `runs/shared/run_i/tags/tags-b03-c1/tt0116768.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 CC+AL+BX use{not_applicable; none} → HU | know: subject HU, consent not_stated, harmed; action 3 DR+CC use{not_applicable; none} → PU,CC | acquire,preserve: subject PU, consent unaware, harmed; action 3 DR+CC use{not_applicable; none} → PU,CC | acquire,preserve: subject CC, consent not_applicable; action 15 AL+BX use{not_applicable; none} → BX | know: subject BX, consent not_stated; action 16 AL+BX care{not_applicable; none} → HU | heal,know: subject HU, consent no_one)
    - `animal_experimentation`: tagger no, rule yes (basis: action 7 CC+AL+BX use{not_applicable; none} → SG | know: subject SG, consent no_one, harmed)
- tt0118912 — DNA — dossier `runs/shared/run_i/dossiers/tt0118912.md`; enrichment `runs/shared/run_i/dossiers/tt0118912.enrichment.md`; facts `runs/shared/run_i/facts/facts-b06-c1/tt0118912.facts.json`; tagger `runs/shared/run_i/tags/tags-b03-c1/tt0118912.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt0164192 — Boltneck — dossier `runs/shared/run_i/dossiers/tt0164192.md`; enrichment `runs/shared/run_i/dossiers/tt0164192.enrichment.md`; facts `runs/shared/run_i/facts/facts-b06-c1/tt0164192.facts.json`; tagger `runs/shared/run_i/tags/tags-b03-c1/tt0164192.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 FR use{not_applicable; none} → EG | know,prove,mastery: subject EG, consent no_one)
- tt0166593 — The Elephant Man — dossier `runs/shared/run_i/dossiers/tt0166593.md`; enrichment `runs/shared/run_i/dossiers/tt0166593.enrichment.md`; facts `runs/shared/run_i/facts/facts-b07-c1/tt0166593.facts.json`; tagger `runs/shared/run_i/tags/tags-b04-c1/tt0166593.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 1 TR discover{not_applicable; none} → ME,KN | know: subject ME, consent not_stated)
- tt0251075 — Evolution — dossier `runs/shared/run_i/dossiers/tt0251075.md`; enrichment `runs/shared/run_i/dossiers/tt0251075.enrichment.md`; facts `runs/shared/run_i/facts/facts-b07-c1/tt0251075.facts.json`; tagger `runs/shared/run_i/tags/tags-b04-c1/tt0251075.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 1 IK care{not_applicable; none} → SO | protect: subject SO, consent not_stated, harmed)
- tt0265198 — Gangland — dossier `runs/shared/run_i/dossiers/tt0265198.md`; enrichment `runs/shared/run_i/dossiers/tt0265198.enrichment.md`; facts `runs/shared/run_i/facts/facts-b07-c1/tt0265198.facts.json`; tagger `runs/shared/run_i/tags/tags-b04-c1/tt0265198.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 AL use{not_applicable; none} → SI,PL | know,preserve: subject SI, consent not_stated; action 4 LU use{not_applicable; none} → HE | enhance,weapon: subject HE, consent not_stated)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime [{'field': 'genetic', 'value': 'clandestine'}, {'field': 'medical_research', 'value': 'exceptional'}]; access [{'field': 'genetic', 'value': 'not_applicable'}, {'field': 'medical_research', 'value': 'not_applicable'}])
- tt0438427 — Side Effects — dossier `runs/shared/run_i/dossiers/tt0438427.md`; enrichment `runs/shared/run_i/dossiers/tt0438427.enrichment.md`; facts `runs/shared/run_i/facts/facts-b09-c1/tt0438427.facts.json`; tagger `runs/shared/run_i/tags/tags-b05-c1/tt0438427.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 1 BA+FE use{not_applicable; none} → TP | know: subject TP, consent not_stated, harmed)
- tt0506494 — A City Under Plague — dossier `runs/shared/run_i/dossiers/tt0506494.md`; enrichment `runs/shared/run_i/dossiers/tt0506494.enrichment.md`; facts `runs/shared/run_i/facts/facts-b09-c1/tt0506494.facts.json`; tagger `runs/shared/run_i/tags/tags-b05-c1/tt0506494.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed (medical))

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_i/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_i/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
