You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_r/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt11833724 — Episode #1.1 — dossier `runs/shared/run_r/dossiers/tt11833724.md`; enrichment `runs/shared/run_r/dossiers/tt11833724.enrichment.md`; facts `runs/shared/run_r/facts/facts-b13-c1/tt11833724.facts.json`; tagger `runs/shared/run_r/tags/tags-b07-c1/tt11833724.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt12875782 — Freaks: You're One of Us — dossier `runs/shared/run_r/dossiers/tt12875782.md`; enrichment `runs/shared/run_r/dossiers/tt12875782.enrichment.md`; facts `runs/shared/run_r/facts/facts-b14-c1/tt12875782.facts.json`; tagger `runs/shared/run_r/tags/tags-b07-c1/tt12875782.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 16 ST care{none; disease} → KA | protect,control)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt1327763 — Solitary — dossier `runs/shared/run_r/dossiers/tt1327763.md`; enrichment `runs/shared/run_r/dossiers/tt1327763.enrichment.md`; facts `runs/shared/run_r/facts/facts-b14-c1/tt1327763.facts.json`; tagger `runs/shared/run_r/tags/tags-b07-c1/tt1327763.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 3 RZ care{not_applicable; none} → SA | heal,know: subject SA, consent deceived; action 5 SA care{not_applicable; none} → SA | heal,know: subject SA, consent not_applicable)
- tt13279628 — Secretos de familia — dossier `runs/shared/run_r/dossiers/tt13279628.md`; enrichment `runs/shared/run_r/dossiers/tt13279628.enrichment.md`; facts `runs/shared/run_r/facts/facts-b14-c1/tt13279628.facts.json`; tagger `runs/shared/run_r/tags/tags-b07-c1/tt13279628.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
- tt14471774 — Mastemah — dossier `runs/shared/run_r/dossiers/tt14471774.md`; enrichment `runs/shared/run_r/dossiers/tt14471774.enrichment.md`; facts `runs/shared/run_r/facts/facts-b14-c1/tt14471774.facts.json`; tagger `runs/shared/run_r/tags/tags-b07-c1/tt14471774.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 LO use{not_applicable; none} → GU,LO | know: subject GU, consent not_stated, harmed; action 2 LO use{not_applicable; none} → GU,LO | know: subject LO, consent not_applicable, harmed)
- tt15825188 — What Remains — dossier `runs/shared/run_r/dossiers/tt15825188.md`; enrichment `runs/shared/run_r/dossiers/tt15825188.enrichment.md`; facts `runs/shared/run_r/facts/facts-b15-c1/tt15825188.facts.json`; tagger `runs/shared/run_r/tags/tags-b08-c1/tt15825188.tags.json`
    - `donor_conception`: tagger yes, rule no (basis: no assisted reproduction with a third-party donor)
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed (psychiatric))
- tt2069189 — An Unjust Death — dossier `runs/shared/run_r/dossiers/tt2069189.md`; enrichment `runs/shared/run_r/dossiers/tt2069189.enrichment.md`; facts `runs/shared/run_r/facts/facts-b15-c1/tt2069189.facts.json`; tagger `runs/shared/run_r/tags/tags-b08-c1/tt2069189.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 1 LL discover{not_applicable; none} → DA,BR,K1 | know: subject DA, consent not_stated; action 1 LL discover{not_applicable; none} → DA,BR,K1 | know: subject BR, consent not_stated)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt2208020 — The Brain Man — dossier `runs/shared/run_r/dossiers/tt2208020.md`; enrichment `runs/shared/run_r/dossiers/tt2208020.enrichment.md`; facts `runs/shared/run_r/facts/facts-b15-c1/tt2208020.facts.json`; tagger `runs/shared/run_r/tags/tags-b08-c1/tt2208020.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Suzuki: born without feeling, or made a killer')
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt2243399 — Manasaare — dossier `runs/shared/run_r/dossiers/tt2243399.md`; enrichment `runs/shared/run_r/dossiers/tt2243399.enrichment.md`; facts `runs/shared/run_r/facts/facts-b15-c1/tt2243399.facts.json`; tagger `runs/shared/run_r/tags/tags-b08-c1/tt2243399.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt3089978 — Sorrow and Joy — dossier `runs/shared/run_r/dossiers/tt3089978.md`; enrichment `runs/shared/run_r/dossiers/tt3089978.enrichment.md`; facts `runs/shared/run_r/facts/facts-b16-c1/tt3089978.facts.json`; tagger `runs/shared/run_r/tags/tags-b08-c1/tt3089978.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: participant SI genetic_status disease_variant; participant LU genetic_status disease_variant)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_r/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_r/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
