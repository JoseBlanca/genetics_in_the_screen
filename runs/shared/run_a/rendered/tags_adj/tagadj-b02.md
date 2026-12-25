You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_a/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt13546518 — 6 — dossier `runs/shared/run_a/dossiers/tt13546518.md`; enrichment `runs/shared/run_a/dossiers/tt13546518.enrichment.md`; facts `runs/shared/run_a/facts/facts-b04-c1/tt13546518.facts.json`; tagger `runs/shared/run_a/tags/tags-b02-c1/tt13546518.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal)
- tt1379395 — An Honest Mistake — dossier `runs/shared/run_a/dossiers/tt1379395.md`; enrichment `runs/shared/run_a/dossiers/tt1379395.enrichment.md`; facts `runs/shared/run_a/facts/facts-b04-c1/tt1379395.facts.json`; tagger `runs/shared/run_a/tags/tags-b02-c1/tt1379395.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 11 DS care{not_applicable; none} → JH,BB | heal: subject JH, consent no_one, harmed; action 11 DS care{not_applicable; none} → JH,BB | heal: subject BB, consent no_one)
- tt14229058 — Chuzhal — dossier `runs/shared/run_a/dossiers/tt14229058.md`; enrichment `runs/shared/run_a/dossiers/tt14229058.enrichment.md`; facts `runs/shared/run_a/facts/facts-b04-c1/tt14229058.facts.json`; tagger `runs/shared/run_a/tags/tags-b02-c1/tt14229058.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal)
- tt17023920 — Don't Forget I Love You — dossier `runs/shared/run_a/dossiers/tt17023920.md`; enrichment `runs/shared/run_a/dossiers/tt17023920.enrichment.md`; facts `runs/shared/run_a/facts/facts-b04-c1/tt17023920.facts.json`; tagger `runs/shared/run_a/tags/tags-b02-c1/tt17023920.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 PH care{not_applicable; none} → LY | heal: subject LY, consent not_stated; action 10 XX care{not_applicable; none} → LY,XX | heal: subject LY, consent unaware; action 10 XX care{not_applicable; none} → LY,XX | heal: subject XX, consent not_applicable, harmed)
- tt1720189 — The Lost Episode — dossier `runs/shared/run_a/dossiers/tt1720189.md`; enrichment `runs/shared/run_a/dossiers/tt1720189.enrichment.md`; facts `runs/shared/run_a/facts/facts-b05-c1/tt1720189.facts.json`; tagger `runs/shared/run_a/tags/tags-b03-c1/tt1720189.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 PN use{not_applicable; none} → PT | know,labour: subject PT, consent not_stated, harmed)
- tt19355272 — Guilty Minds — dossier `runs/shared/run_a/dossiers/tt19355272.md`; enrichment `runs/shared/run_a/dossiers/tt19355272.enrichment.md`; facts `runs/shared/run_a/facts/facts-b11-c1/tt19355272.facts.json`; tagger `runs/shared/run_a/tags/tags-b08-c1/tt19355272.tags.json`
    - of this series, only the episodes that have a dossier are coded
    - `eugenics`: tagger no, rule yes (basis: action 15 PY+CL create{assisted_reproduction,selection; sex} → BO,CL | reproduce,shape_heredity; action 17 GV+KV+PY create{assisted_reproduction,selection; sex} → AM,GV | reproduce,shape_heredity; action 15 PY+CL create{assisted_reproduction,selection; sex} → BO,CL | reproduce,shape_heredity (selection for a population))
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal (reproductive))
- tt1985176 — Perfect Baby — dossier `runs/shared/run_a/dossiers/tt1985176.md`; enrichment `runs/shared/run_a/dossiers/tt1985176.enrichment.md`; facts `runs/shared/run_a/facts/facts-b05-c1/tt1985176.facts.json`; tagger `runs/shared/run_a/tags/tags-b03-c1/tt1985176.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 2 SB create{not_applicable; none} → CL,EM,LE | reproduce,shape_heredity)
- tt3475192 — La Virgen de la Calle — dossier `runs/shared/run_a/dossiers/tt3475192.md`; enrichment `runs/shared/run_a/dossiers/tt3475192.enrichment.md`; facts `runs/shared/run_a/facts/facts-b12-c1/tt3475192.facts.json`; tagger `runs/shared/run_a/tags/tags-b09-c1/tt3475192.tags.json`
    - of this series, only the episodes that have a dossier are coded
    - `donor_conception`: tagger no, rule yes (basis: action 3 GO+CN create{not_applicable; none} → CH,JP,MV | reproduce (third-party source JP))
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal (reproductive))
- tt4118626 — Heart of the Matter — dossier `runs/shared/run_a/dossiers/tt4118626.md`; enrichment `runs/shared/run_a/dossiers/tt4118626.enrichment.md`; facts `runs/shared/run_a/facts/facts-b06-c1/tt4118626.facts.json`; tagger `runs/shared/run_a/tags/tags-b03-c1/tt4118626.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal (medical))
- tt7948998 — God Friended Me — dossier `runs/shared/run_a/dossiers/tt7948998.md`; enrichment `runs/shared/run_a/dossiers/tt7948998.enrichment.md`; facts `runs/shared/run_a/facts/facts-b13-c1/tt7948998.facts.json`; tagger `runs/shared/run_a/tags/tags-b10-c1/tt7948998.tags.json`
    - of this series, only the episodes that have a dossier are coded
    - `hereditary_disease`: tagger no, rule yes (basis: action 14 DC discover{molecular_test; disease} → AL,KM | know,heal; action 15 DC reveal{molecular_test; disease} → AL,MF,KM | inform,heal)
    - `predictive_testing`: tagger no, rule yes (basis: action 14 DC discover{molecular_test; disease} → AL,KM | know,heal; action 15 DC reveal{molecular_test; disease} → AL,MF,KM | inform,heal)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_a/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_a/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
