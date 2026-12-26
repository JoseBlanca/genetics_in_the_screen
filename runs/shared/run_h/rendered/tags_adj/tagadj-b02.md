You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_h/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0098193 — The Return of Swamp Thing — dossier `runs/shared/run_h/dossiers/tt0098193.md`; enrichment `runs/shared/run_h/dossiers/tt0098193.enrichment.md`; facts `runs/shared/run_h/facts/facts-b04-c1/tt0098193.facts.json`; tagger `runs/shared/run_h/tags/tags-b02-c1/tt0098193.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 9 AR discover{molecular_test; whole_genome,lifespan} → AB,KC | identify,material)
- tt0105215 — Rain Without Thunder — dossier `runs/shared/run_h/dossiers/tt0105215.md`; enrichment `runs/shared/run_h/dossiers/tt0105215.enrichment.md`; facts `runs/shared/run_h/facts/facts-b04-c1/tt0105215.facts.json`; tagger `runs/shared/run_h/tags/tags-b02-c1/tt0105215.tags.json`
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime [{'society': 'ST', 'value': 'clandestine'}, {'society': 'SC', 'value': 'normalised'}]; access [{'society': 'ST', 'value': 'unequal'}, {'society': 'SC', 'value': 'universal'}])
- tt0119657 — Men with Guns — dossier `runs/shared/run_h/dossiers/tt0119657.md`; enrichment `runs/shared/run_h/dossiers/tt0119657.enrichment.md`; facts `runs/shared/run_h/facts/facts-b05-c1/tt0119657.facts.json`; tagger `runs/shared/run_h/tags/tags-b03-c1/tt0119657.tags.json`
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime normalised; access unequal)
- tt0167832 — Cold Harvest — dossier `runs/shared/run_h/dossiers/tt0167832.md`; enrichment `runs/shared/run_h/dossiers/tt0167832.enrichment.md`; facts `runs/shared/run_h/facts/facts-b05-c1/tt0167832.facts.json`; tagger `runs/shared/run_h/tags/tags-b03-c1/tt0167832.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 RV discover{molecular_test; disease} → CA,OL,GK | know; action 3 OL transmit{natural_reproduction; disease} → FE | not_applicable; action 4 EC+VI use{none; disease} → CA,OL | heal,know; action 9 VI discover{molecular_test; disease} → FE,CR,FG | identify; action 12 EC discover{molecular_test; disease} → FE,CR,FG | identify; action 14 EC use{none; disease} → CR,FE | heal; action 15 LR+GA confine{none; disease} → CR,FE | acquire)
    - `predictive_testing`: tagger no, rule yes (basis: action 2 RV discover{molecular_test; disease} → CA,OL,GK | know; action 9 VI discover{molecular_test; disease} → FE,CR,FG | identify; action 12 EC discover{molecular_test; disease} → FE,CR,FG | identify)
    - `human_experimentation`: tagger no, rule yes (basis: action 4 EC+VI use{none; disease} → CA,OL | heal,know: subject CA, consent not_stated; action 4 EC+VI use{none; disease} → CA,OL | heal,know: subject OL, consent not_stated)
- tt0280593 — Blue Demon: El Demonio Azul — dossier `runs/shared/run_h/dossiers/tt0280593.md`; enrichment `runs/shared/run_h/dossiers/tt0280593.enrichment.md`; facts `runs/shared/run_h/facts/facts-b07-c1/tt0280593.facts.json`; tagger `runs/shared/run_h/tags/tags-b04-c1/tt0280593.tags.json`
    - `evolution`: tagger no, rule yes (basis: action 3 SA modify{evolution; behaviour,appearance} → SA | know; action 7 CA modify{evolution; behaviour,ability,appearance} → SV | know,enhance; action 14 CA modify{evolution; behaviour,ability,appearance} → SG | weapon,enhance; action 19 CA modify{evolution; ability,behaviour,appearance} → CA | know,enhance,mastery)
    - `animal_experimentation`: tagger no, rule yes (basis: action 16 CA use{not_applicable; none} → RB | know: subject RB, consent no_one)
- tt0345177 — Ek Doctor Ki Maut — dossier `runs/shared/run_h/dossiers/tt0345177.md`; enrichment `runs/shared/run_h/dossiers/tt0345177.enrichment.md`; facts `runs/shared/run_h/facts/facts-b07-c1/tt0345177.facts.json`; tagger `runs/shared/run_h/tags/tags-b04-c1/tt0345177.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 DR use{not_applicable; none} → MI | know: subject MI, consent no_one, harmed; action 3 DR use{not_applicable; none} → MK | know: subject MK, consent no_one)
- tt0480249 — I Am Legend — dossier `runs/shared/run_h/dossiers/tt0480249.md`; enrichment `runs/shared/run_h/dossiers/tt0480249.enrichment.md`; facts `runs/shared/run_h/facts/facts-b07-c1/tt0480249.facts.json`; tagger `runs/shared/run_h/tags/tags-b04-c1/tt0480249.tags.json`
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
    - `animal_experimentation`: tagger no, rule yes (basis: action 8 NV use{not_applicable; none} → RT | know,heal: subject RT, consent no_one)
- tt0484273 — The Dark Hour — dossier `runs/shared/run_h/dossiers/tt0484273.md`; enrichment `runs/shared/run_h/dossiers/tt0484273.enrichment.md`; facts `runs/shared/run_h/facts/facts-b08-c1/tt0484273.facts.json`; tagger `runs/shared/run_h/tags/tags-b04-c1/tt0484273.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 1 EN use{not_applicable; none} → PR | know,weapon: subject PR, consent overridden, harmed)
- tt0621593 — Blutrote Rosen — dossier `runs/shared/run_h/dossiers/tt0621593.md`; enrichment `runs/shared/run_h/dossiers/tt0621593.enrichment.md`; facts `runs/shared/run_h/facts/facts-b09-c1/tt0621593.facts.json`; tagger `runs/shared/run_h/tags/tags-b05-c1/tt0621593.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 2 DO+HO care{not_applicable; none} → PT | heal,know: subject PT, consent not_stated)
- tt0719102 — Return to the Underground — dossier `runs/shared/run_h/dossiers/tt0719102.md`; enrichment `runs/shared/run_h/dossiers/tt0719102.enrichment.md`; facts `runs/shared/run_h/facts/facts-b09-c1/tt0719102.facts.json`; tagger `runs/shared/run_h/tags/tags-b05-c1/tt0719102.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `human_experimentation`: tagger no, rule yes (basis: action 6 DON+BR modify{unexplained; appearance,behaviour} → SY | heal: subject SY, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_h/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_h/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
