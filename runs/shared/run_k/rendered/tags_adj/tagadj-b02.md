You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_k/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0107715 — Nukie — dossier `runs/shared/run_k/dossiers/tt0107715.md`; enrichment `runs/shared/run_k/dossiers/tt0107715.enrichment.md`; facts `runs/shared/run_k/facts/facts-b05-c1/tt0107715.facts.json`; tagger `runs/shared/run_k/tags/tags-b03-c1/tt0107715.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0128755 — Time Tracers — dossier `runs/shared/run_k/dossiers/tt0128755.md`; enrichment `runs/shared/run_k/dossiers/tt0128755.enrichment.md`; facts `runs/shared/run_k/facts/facts-b06-c1/tt0128755.facts.json`; tagger `runs/shared/run_k/tags/tags-b03-c1/tt0128755.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0222355 — Shark Attack 2 — dossier `runs/shared/run_k/dossiers/tt0222355.md`; enrichment `runs/shared/run_k/dossiers/tt0222355.enrichment.md`; facts `runs/shared/run_k/facts/facts-b07-c1/tt0222355.facts.json`; tagger `runs/shared/run_k/tags/tags-b04-c1/tt0222355.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0274584 — The Jennie Project — dossier `runs/shared/run_k/dossiers/tt0274584.md`; enrichment `runs/shared/run_k/dossiers/tt0274584.enrichment.md`; facts `runs/shared/run_k/facts/facts-b07-c1/tt0274584.facts.json`; tagger `runs/shared/run_k/tags/tags-b04-c1/tt0274584.tags.json`
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
- tt0278089 — Terror of Prehistoric Bloody Monster from Space — dossier `runs/shared/run_k/dossiers/tt0278089.md`; enrichment `runs/shared/run_k/dossiers/tt0278089.enrichment.md`; facts `runs/shared/run_k/facts/facts-b08-c1/tt0278089.facts.json`; tagger `runs/shared/run_k/tags/tags-b04-c1/tt0278089.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 10 DM modify{not_stated; intelligence,ability,appearance} → LA | shape_heredity,enhance,know)
- tt0282123 — A Ring of Endless Light — dossier `runs/shared/run_k/dossiers/tt0282123.md`; enrichment `runs/shared/run_k/dossiers/tt0282123.enrichment.md`; facts `runs/shared/run_k/facts/facts-b08-c1/tt0282123.facts.json`; tagger `runs/shared/run_k/tags/tags-b04-c1/tt0282123.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 16 VI+AD use{not_applicable; none} → EN,BA,VI | know: subject VI, consent agreed, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 6 AD+VI use{not_applicable; none} → BA | know: subject BA, consent not_applicable; action 16 VI+AD use{not_applicable; none} → EN,BA,VI | know: subject EN, consent not_applicable; action 16 VI+AD use{not_applicable; none} → EN,BA,VI | know: subject BA, consent not_applicable)
- tt0293346 — Legend of the Chupacabra — dossier `runs/shared/run_k/dossiers/tt0293346.md`; enrichment `runs/shared/run_k/dossiers/tt0293346.enrichment.md`; facts `runs/shared/run_k/facts/facts-b08-c1/tt0293346.facts.json`; tagger `runs/shared/run_k/tags/tags-b04-c1/tt0293346.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `dna_identification`: tagger no, rule yes (basis: action 16 ME+HD discover{molecular_test; ancestry,whole_genome} → KC,CH | know,identify)
- tt0302739 — The Lost World — dossier `runs/shared/run_k/dossiers/tt0302739.md`; enrichment `runs/shared/run_k/dossiers/tt0302739.enrichment.md`; facts `runs/shared/run_k/facts/facts-b08-c1/tt0302739.facts.json`; tagger `runs/shared/run_k/tags/tags-b04-c1/tt0302739.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0473105 — Vampire Bats — dossier `runs/shared/run_k/dossiers/tt0473105.md`; enrichment `runs/shared/run_k/dossiers/tt0473105.enrichment.md`; facts `runs/shared/run_k/facts/facts-b10-c1/tt0473105.facts.json`; tagger `runs/shared/run_k/tags/tags-b05-c1/tt0473105.tags.json`
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
- tt0686860 — Across the Andes by Frog — dossier `runs/shared/run_k/dossiers/tt0686860.md`; enrichment `runs/shared/run_k/dossiers/tt0686860.enrichment.md`; facts `runs/shared/run_k/facts/facts-b10-c1/tt0686860.facts.json`; tagger `runs/shared/run_k/tags/tags-b05-c1/tt0686860.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 SN+BI use{not_applicable; none} → FR,HF | know,prove: subject FR, consent not_applicable, harmed; action 2 SN+BI use{not_applicable; none} → FR,HF | know,prove: subject HF, consent not_applicable, harmed; action 5 SN use{not_applicable; none} → FR | know,prove: subject FR, consent not_applicable, harmed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_k/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_k/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
