You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_p/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0487191 — Coral Reef Legend: Elfie of the Blue Sea — dossier `runs/shared/run_p/dossiers/tt0487191.md`; enrichment `runs/shared/run_p/dossiers/tt0487191.enrichment.md`; facts `runs/shared/run_p/facts/facts-b11-c1/tt0487191.facts.json`; tagger `runs/shared/run_p/tags/tags-b06-c1/tt0487191.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0595616 — Growing Pains — dossier `runs/shared/run_p/dossiers/tt0595616.md`; enrichment `runs/shared/run_p/dossiers/tt0595616.enrichment.md`; facts `runs/shared/run_p/facts/facts-b12-c1/tt0595616.facts.json`; tagger `runs/shared/run_p/tags/tags-b06-c1/tt0595616.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `animal_experimentation`: tagger no, rule yes (basis: action 4 TE use{not_applicable; none} → RB,TE | know,food: subject RB, consent no_one)
- tt0888245 — Men of Little Faith — dossier `runs/shared/run_p/dossiers/tt0888245.md`; enrichment `runs/shared/run_p/dossiers/tt0888245.enrichment.md`; facts `runs/shared/run_p/facts/facts-b13-c1/tt0888245.facts.json`; tagger `runs/shared/run_p/tags/tags-b07-c1/tt0888245.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 PA+CH use{not_applicable; none} → SE | know: subject SE, consent not_applicable, harmed; action 8 PA+CH use{not_applicable; none} → HE,HN | know: subject HE, consent not_applicable; action 8 PA+CH use{not_applicable; none} → HE,HN | know: subject HN, consent not_applicable, harmed; action 13 PA+RO+CH use{not_applicable; none} → SV,SU | prove,know,protect: subject SV, consent not_applicable; action 13 PA+RO+CH use{not_applicable; none} → SV,SU | prove,know,protect: subject SU, consent not_applicable, harmed)
- tt15423134 — And Then Come the Nightjars — dossier `runs/shared/run_p/dossiers/tt15423134.md`; enrichment `runs/shared/run_p/dossiers/tt15423134.enrichment.md`; facts `runs/shared/run_p/facts/facts-b14-c1/tt15423134.facts.json`; tagger `runs/shared/run_p/tags/tags-b07-c1/tt15423134.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed (nature_practice))
- tt2108057 — Gorilla My Dreams — dossier `runs/shared/run_p/dossiers/tt2108057.md`; enrichment `runs/shared/run_p/dossiers/tt2108057.enrichment.md`; facts `runs/shared/run_p/facts/facts-b15-c1/tt2108057.facts.json`; tagger `runs/shared/run_p/tags/tags-b08-c1/tt2108057.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `animal_experimentation`: tagger no, rule yes (basis: action 4 NA use{not_applicable; none} → WB | know: subject WB, consent not_applicable)
- tt3113836 — Strange Nature — dossier `runs/shared/run_p/dossiers/tt3113836.md`; enrichment `runs/shared/run_p/dossiers/tt3113836.enrichment.md`; facts `runs/shared/run_p/facts/facts-b17-c1/tt3113836.facts.json`; tagger `runs/shared/run_p/tags/tags-b09-c1/tt3113836.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt3359650 — Crushed — dossier `runs/shared/run_p/dossiers/tt3359650.md`; enrichment `runs/shared/run_p/dossiers/tt3359650.enrichment.md`; facts `runs/shared/run_p/facts/facts-b17-c1/tt3359650.facts.json`; tagger `runs/shared/run_p/tags/tags-b09-c1/tt3359650.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 2 IV+HA use{not_applicable; none} → VN,WH,CT,MC,MD | enhance,food)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt4881806 — Jurassic World: Fallen Kingdom — dossier `runs/shared/run_p/dossiers/tt4881806.md`; enrichment `runs/shared/run_p/dossiers/tt4881806.enrichment.md`; facts `runs/shared/run_p/facts/facts-b18-c1/tt4881806.facts.json`; tagger `runs/shared/run_p/tags/tags-b09-c1/tt4881806.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt5774054 — Dolphin Kick — dossier `runs/shared/run_p/dossiers/tt5774054.md`; enrichment `runs/shared/run_p/dossiers/tt5774054.enrichment.md`; facts `runs/shared/run_p/facts/facts-b18-c1/tt5774054.facts.json`; tagger `runs/shared/run_p/tags/tags-b09-c1/tt5774054.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 SI use{not_applicable; none} → DO | know: subject DO, consent not_applicable)
- tt9144838 — The Prince's Voyage — dossier `runs/shared/run_p/dossiers/tt9144838.md`; enrichment `runs/shared/run_p/dossiers/tt9144838.enrichment.md`; facts `runs/shared/run_p/facts/facts-b19-c1/tt9144838.facts.json`; tagger `runs/shared/run_p/tags/tags-b10-c1/tt9144838.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
    - `animal_experimentation`: tagger no, rule yes (basis: action 5 AB+EL+NE use{not_applicable; none} → PR,KN | know,prove: subject PR, consent overridden, harmed)
    - `dystopia`: tagger yes, rule no (basis: time other_world; regime clandestine; access not_applicable)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_p/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_p/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
