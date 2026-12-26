You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_h/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0764037 — Tankin' It to the Streets — dossier `runs/shared/run_h/dossiers/tt0764037.md`; enrichment `runs/shared/run_h/dossiers/tt0764037.enrichment.md`; facts `runs/shared/run_h/facts/facts-b09-c1/tt0764037.facts.json`; tagger `runs/shared/run_h/tags/tags-b05-c1/tt0764037.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what made Bill what he is: the army's shots or himself')
- tt11580602 — Crispr Sistr — dossier `runs/shared/run_h/dossiers/tt11580602.md`; enrichment `runs/shared/run_h/dossiers/tt11580602.enrichment.md`; facts `runs/shared/run_h/facts/facts-b11-c1/tt11580602.facts.json`; tagger `runs/shared/run_h/tags/tags-b06-c1/tt11580602.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `predictive_testing`: tagger no, rule yes (basis: action 12 not_stated discover{molecular_test; disease} → KN,BR | know,identify)
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 SU use{selection,engineering; disease} → RA | know: subject RA, consent no_one)
- tt1174954 — Resident Evil: Degeneration — dossier `runs/shared/run_h/dossiers/tt1174954.md`; enrichment `runs/shared/run_h/dossiers/tt1174954.enrichment.md`; facts `runs/shared/run_h/facts/facts-b11-c1/tt1174954.facts.json`; tagger `runs/shared/run_h/tags/tags-b06-c1/tt1174954.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 18 CU modify{contagion,biologic; ability,appearance,behaviour} → CU | weapon,enhance; action 18 CU modify{contagion,biologic; ability,appearance,behaviour} → CU | weapon,enhance (super-soldier))
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `human_experimentation`: tagger no, rule yes (basis: action 6 WP use{not_applicable; none} → IN | know,protect: subject IN, consent not_stated)
- tt1270096 — The Invisible Chronicles — dossier `runs/shared/run_h/dossiers/tt1270096.md`; enrichment `runs/shared/run_h/dossiers/tt1270096.enrichment.md`; facts `runs/shared/run_h/facts/facts-b12-c1/tt1270096.facts.json`; tagger `runs/shared/run_h/tags/tags-b06-c1/tt1270096.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 3 GR use{not_applicable; none} → GR | know,enhance: subject GR, consent agreed, harmed)
- tt12876244 — Party Unity — dossier `runs/shared/run_h/dossiers/tt12876244.md`; enrichment `runs/shared/run_h/dossiers/tt12876244.enrichment.md`; facts `runs/shared/run_h/facts/facts-b12-c1/tt12876244.facts.json`; tagger `runs/shared/run_h/tags/tags-b06-c1/tt12876244.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 6 DJ+LI+ER damage{not_applicable; none} → BU | acquire: subject BU, consent deceived, harmed; action 9 DJ use{not_applicable; none} → ER,DJ | bond,know: subject ER, consent agreed, harmed; action 9 DJ use{not_applicable; none} → ER,DJ | bond,know: subject DJ, consent not_applicable)
- tt13964142 — Well Played, Crackers — dossier `runs/shared/run_h/dossiers/tt13964142.md`; enrichment `runs/shared/run_h/dossiers/tt13964142.enrichment.md`; facts `runs/shared/run_h/facts/facts-b13-c1/tt13964142.facts.json`; tagger `runs/shared/run_h/tags/tags-b07-c1/tt13964142.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_enhancement`: tagger no, rule yes (basis: action 1 GO use{not_applicable; none} → CL | enhance,know)
- tt15048078 — Die gong mie shu — dossier `runs/shared/run_h/dossiers/tt15048078.md`; enrichment `runs/shared/run_h/dossiers/tt15048078.enrichment.md`; facts `runs/shared/run_h/facts/facts-b13-c1/tt15048078.facts.json`; tagger `runs/shared/run_h/tags/tags-b07-c1/tt15048078.tags.json`
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt16252620 — Out of the mouths of babes oft times come gems. — dossier `runs/shared/run_h/dossiers/tt16252620.md`; enrichment `runs/shared/run_h/dossiers/tt16252620.enrichment.md`; facts `runs/shared/run_h/facts/facts-b14-c1/tt16252620.facts.json`; tagger `runs/shared/run_h/tags/tags-b07-c1/tt16252620.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 MT use{not_applicable; none} → MT | know,enhance: subject MT, consent agreed, harmed)
- tt19766558 — Zombae — dossier `runs/shared/run_h/dossiers/tt19766558.md`; enrichment `runs/shared/run_h/dossiers/tt19766558.enrichment.md`; facts `runs/shared/run_h/facts/facts-b14-c1/tt19766558.facts.json`; tagger `runs/shared/run_h/tags/tags-b07-c1/tt19766558.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 2 AG confine{none; behaviour,lifespan} → SU | weapon,preserve (by_heredity); action 5 AG+BX confine{none; behaviour,lifespan} → NO | weapon,preserve (by_heredity); action 15 FA confine{none; behaviour,lifespan} → BI,CH | acquire,weapon (by_heredity); action 22 BX confine{none; behaviour,lifespan} → MR,BX | preserve (by_heredity))
- tt2524674 — Wetlands — dossier `runs/shared/run_h/dossiers/tt2524674.md`; enrichment `runs/shared/run_h/dossiers/tt2524674.enrichment.md`; facts `runs/shared/run_h/facts/facts-b14-c1/tt2524674.facts.json`; tagger `runs/shared/run_h/tags/tags-b07-c1/tt2524674.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 not_stated prevent{none; behaviour} → HE,FC | shape_heredity)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_h/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_h/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
