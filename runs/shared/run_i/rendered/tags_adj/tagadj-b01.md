You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_i/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0057829 — Intentions of Murder — dossier `runs/shared/run_i/dossiers/tt0057829.md`; enrichment `runs/shared/run_i/dossiers/tt0057829.enrichment.md`; facts `runs/shared/run_i/facts/facts-b01-c1/tt0057829.facts.json`; tagger `runs/shared/run_i/tags/tags-b01-c1/tt0057829.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 13 RI discover{molecular_test; kinship} → FE,KF | identify)
- tt0063549 — Satanik — dossier `runs/shared/run_i/dossiers/tt0063549.md`; enrichment `runs/shared/run_i/dossiers/tt0063549.enrichment.md`; facts `runs/shared/run_i/facts/facts-b02-c1/tt0063549.facts.json`; tagger `runs/shared/run_i/tags/tags-b01-c1/tt0063549.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 7 BA use{not_applicable; none} → BA | enhance: subject BA, consent agreed, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 GR use{not_applicable; none} → AN | know: subject AN, consent no_one, harmed)
- tt0067847 — They Call It Murder — dossier `runs/shared/run_i/dossiers/tt0067847.md`; enrichment `runs/shared/run_i/dossiers/tt0067847.enrichment.md`; facts `runs/shared/run_i/facts/facts-b02-c1/tt0067847.facts.json`; tagger `runs/shared/run_i/tags/tags-b01-c1/tt0067847.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 1 GA care{not_applicable; none} → RC | enhance)
- tt0070593 — Crimson, the Color of Blood — dossier `runs/shared/run_i/dossiers/tt0070593.md`; enrichment `runs/shared/run_i/dossiers/tt0070593.enrichment.md`; facts `runs/shared/run_i/facts/facts-b02-c1/tt0070593.facts.json`; tagger `runs/shared/run_i/tags/tags-b01-c1/tt0070593.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 5 AN+TE care{not_applicable; none} → SU,SD | heal,know: subject SU, consent proxy, harmed; action 5 AN+TE care{not_applicable; none} → SU,SD | heal,know: subject SD, consent overridden)
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 TE+AN use{not_applicable; none} → LA | know: subject LA, consent no_one)
- tt0072431 — Young Frankenstein — dossier `runs/shared/run_i/dossiers/tt0072431.md`; enrichment `runs/shared/run_i/dossiers/tt0072431.enrichment.md`; facts `runs/shared/run_i/facts/facts-b02-c1/tt0072431.facts.json`; tagger `runs/shared/run_i/tags/tags-b01-c1/tt0072431.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 16 FR care{not_applicable; none} → CR,FR | heal: subject CR, consent not_stated)
- tt0075859 — The Clones of Bruce Lee — dossier `runs/shared/run_i/dossiers/tt0075859.md`; enrichment `runs/shared/run_i/dossiers/tt0075859.enrichment.md`; facts `runs/shared/run_i/facts/facts-b03-c1/tt0075859.facts.json`; tagger `runs/shared/run_i/tags/tags-b02-c1/tt0075859.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 4 NG use{not_applicable; none} → BM | weapon,enhance,know: subject BM, consent not_stated)
- tt0081572 — The Six Thousand Dollar Nigger — dossier `runs/shared/run_i/dossiers/tt0081572.md`; enrichment `runs/shared/run_i/dossiers/tt0081572.enrichment.md`; facts `runs/shared/run_i/facts/facts-b03-c1/tt0081572.facts.json`; tagger `runs/shared/run_i/tags/tags-b02-c1/tt0081572.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 DI use{not_applicable; none} → MI | know: subject MI, consent no_one, harmed)
- tt0083849 — Dr. Jekyll's Dungeon of Death — dossier `runs/shared/run_i/dossiers/tt0083849.md`; enrichment `runs/shared/run_i/dossiers/tt0083849.enrichment.md`; facts `runs/shared/run_i/facts/facts-b04-c1/tt0083849.facts.json`; tagger `runs/shared/run_i/tags/tags-b02-c1/tt0083849.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 JE use{not_applicable; none} → BU,CO | reproduce,food: subject BU, consent no_one, harmed; action 2 JE use{not_applicable; none} → BU,CO | reproduce,food: subject CO, consent no_one, harmed)
- tt0093286 — It's Alive III: Island of the Alive — dossier `runs/shared/run_i/dossiers/tt0093286.md`; enrichment `runs/shared/run_i/dossiers/tt0093286.enrichment.md`; facts `runs/shared/run_i/facts/facts-b04-c1/tt0093286.facts.json`; tagger `runs/shared/run_i/tags/tags-b02-c1/tt0093286.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 9 EL prevent{none; not_stated} → FC,EL | shape_heredity)
    - `hereditary_disease`: tagger no, rule yes (basis: action 6 SO reject{none; disease} → JV | protect)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 5 JW confine{none; behaviour,ability} → MU,JS | contain,protect (by_heredity); action 6 SO reject{none; disease} → JV | protect (by_heredity); context social_axis minority_allegory)
- tt0096783 — Alien Nation (pilot of the series) — dossier `runs/shared/run_i/dossiers/tt0096783.md`; enrichment `runs/shared/run_i/dossiers/tt0096783.enrichment.md`; facts `runs/shared/run_i/facts/facts-b05-c1/tt0096783.facts.json`; tagger `runs/shared/run_i/tags/tags-b03-c1/tt0096783.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_i/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_i/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
