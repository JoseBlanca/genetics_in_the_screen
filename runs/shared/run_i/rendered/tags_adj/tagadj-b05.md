You are tags adjudicator tagadj-b05 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_i/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (7), with the tags to decide:**
- tt3105254 — Return of the Sinister Six — dossier `runs/shared/run_i/dossiers/tt3105254.md`; enrichment `runs/shared/run_i/dossiers/tt3105254.enrichment.md`; facts `runs/shared/run_i/facts/facts-b17-c1/tt3105254.facts.json`; tagger `runs/shared/run_i/tags/tags-b09-c1/tt3105254.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is the Goblin what Osborn really is, or can he be a reformed man?')
- tt3570210 — The Last Chance — dossier `runs/shared/run_i/dossiers/tt3570210.md`; enrichment `runs/shared/run_i/dossiers/tt3570210.enrichment.md`; facts `runs/shared/run_i/facts/facts-b18-c1/tt3570210.facts.json`; tagger `runs/shared/run_i/tags/tags-b09-c1/tt3570210.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 9 KEL prevent{none; disease} → CHD,HEL | protect)
    - `hereditary_disease`: tagger no, rule yes (basis: action 9 KEL prevent{none; disease} → CHD,HEL | protect; participant CHD genetic_status disease_variant)
    - `human_experimentation`: tagger no, rule yes (basis: action 3 SCI modify{biologic; disease} → SC | protect: subject SC, consent agreed, harmed; action 7 REI discover{unexplained; disease} → PAT,KC | heal,know: subject PAT, consent not_stated)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 SCI use{biologic; disease} → DOG | know: subject DOG, consent no_one, harmed)
- tt4058012 — 96 Souls — dossier `runs/shared/run_i/dossiers/tt4058012.md`; enrichment `runs/shared/run_i/dossiers/tt4058012.enrichment.md`; facts `runs/shared/run_i/facts/facts-b18-c1/tt4058012.facts.json`; tagger `runs/shared/run_i/tags/tags-b09-c1/tt4058012.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `human_experimentation`: tagger no, rule yes (basis: action 7 JAC+MED use{not_applicable; none} → JAC | know,prove: subject JAC, consent agreed, harmed; action 22 RED use{not_applicable; none} → RED | know,acquire: subject RED, consent agreed, harmed; action 24 not_stated use{not_applicable; none} → SUB | know: subject SUB, consent not_stated)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychiatric))
- tt4704918 — Shark Island — dossier `runs/shared/run_i/dossiers/tt4704918.md`; enrichment `runs/shared/run_i/dossiers/tt4704918.enrichment.md`; facts `runs/shared/run_i/facts/facts-b18-c1/tt4704918.facts.json`; tagger `runs/shared/run_i/tags/tags-b09-c1/tt4704918.tags.json`
    - `gene_therapy`: tagger no, rule yes (basis: action 3 PAL modify{biologic; ability} → BRU | know,heal)
- tt5352888 — Doctor X: Gekai Daimon Michiko Special — dossier `runs/shared/run_i/dossiers/tt5352888.md`; enrichment `runs/shared/run_i/dossiers/tt5352888.enrichment.md`; facts `runs/shared/run_i/facts/facts-b19-c1/tt5352888.facts.json`; tagger `runs/shared/run_i/tags/tags-b10-c1/tt5352888.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 10 KI+CC care{not_applicable; none} → HM | heal,prove: subject HM, consent not_stated, harmed)
- tt6164212 — Suitcases of Memories — dossier `runs/shared/run_i/dossiers/tt6164212.md`; enrichment `runs/shared/run_i/dossiers/tt6164212.enrichment.md`; facts `runs/shared/run_i/facts/facts-b19-c1/tt6164212.facts.json`; tagger `runs/shared/run_i/tags/tags-b10-c1/tt6164212.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_experimentation`: tagger no, rule yes (basis: action 4 BR use{not_applicable; none} → AX,EN | know,enhance: subject AX, consent not_stated, harmed; action 4 BR use{not_applicable; none} → AX,EN | know,enhance: subject EN, consent not_stated; action 5 BR modify{not_stated; ability} → AX,EN | enhance: subject AX, consent not_stated; action 5 BR modify{not_stated; ability} → AX,EN | enhance: subject EN, consent not_stated)
- tt8800384 — The Last Serb in Croatia — dossier `runs/shared/run_i/dossiers/tt8800384.md`; enrichment `runs/shared/run_i/dossiers/tt8800384.enrichment.md`; facts `runs/shared/run_i/facts/facts-b20-c1/tt8800384.facts.json`; tagger `runs/shared/run_i/tags/tags-b10-c1/tt8800384.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 not_stated transmit{natural_reproduction; disease,ancestry} → MK | not_applicable; action 10 MI+DR use{none; disease,ancestry} → MK | know; action 15 RS create{biologic; disease,ancestry} → SM,SB | heal,know)
    - `gene_therapy`: tagger no, rule yes (basis: action 16 AR modify{biologic; disease,behaviour,ancestry} → IF | heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 10 MI+DR use{none; disease,ancestry} → MK | know: subject MK, consent no_one, harmed; action 14 MI+FR+MK care{not_applicable; none} → IF | heal,prove: subject IF, consent no_one; action 16 AR modify{biologic; disease,behaviour,ancestry} → IF | heal: subject IF, consent no_one, harmed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_i/tags_adj/tagadj-b05/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_i/tags_adj/tagadj-b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
