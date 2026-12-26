You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_h/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0031909 — The Secret of Dr. Kildare — dossier `runs/shared/run_h/dossiers/tt0031909.md`; enrichment `runs/shared/run_h/dossiers/tt0031909.enrichment.md`; facts `runs/shared/run_h/facts/facts-b01-c1/tt0031909.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0031909.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 NO reveal{inference; disease} → NA,K1 | inform)
- tt0049363 — Indestructible Man — dossier `runs/shared/run_h/dossiers/tt0049363.md`; enrichment `runs/shared/run_h/dossiers/tt0049363.enrichment.md`; facts `runs/shared/run_h/facts/facts-b01-c1/tt0049363.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0049363.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 BR use{not_applicable; none} → LB | know: subject LB, consent no_one)
- tt0057006 — The Ape Woman — dossier `runs/shared/run_h/dossiers/tt0057006.md`; enrichment `runs/shared/run_h/dossiers/tt0057006.enrichment.md`; facts `runs/shared/run_h/facts/facts-b01-c1/tt0057006.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0057006.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 8 DP reveal{inference; disease,appearance} → AN,I1 | inform,shape_heredity; action 9 MA prevent{none; disease,appearance} → CH,MA | shape_heredity; action 10 AN care{unexplained; appearance} → CH | shape_heredity)
    - `human_experimentation`: tagger no, rule yes (basis: action 3 MA use{not_applicable; none} → MA | know: subject MA, consent not_applicable)
- tt0062193 — Gallery of Horror — dossier `runs/shared/run_h/dossiers/tt0062193.md`; enrichment `runs/shared/run_h/dossiers/tt0062193.enrichment.md`; facts `runs/shared/run_h/facts/facts-b01-c1/tt0062193.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0062193.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 3 SE use{not_applicable; none} → SE | know: subject SE, consent not_applicable)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 SP use{not_applicable; none} → CK | know: subject CK, consent no_one)
- tt0063442 — Planet of the Apes — dossier `runs/shared/run_h/dossiers/tt0063442.md`; enrichment `runs/shared/run_h/dossiers/tt0063442.enrichment.md`; facts `runs/shared/run_h/facts/facts-b01-c1/tt0063442.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0063442.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0063465 — Project X — dossier `runs/shared/run_h/dossiers/tt0063465.md`; enrichment `runs/shared/run_h/dossiers/tt0063465.enrichment.md`; facts `runs/shared/run_h/facts/facts-b02-c1/tt0063465.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0063465.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt0065842 — Mr. Superinvisible — dossier `runs/shared/run_h/dossiers/tt0065842.md`; enrichment `runs/shared/run_h/dossiers/tt0065842.enrichment.md`; facts `runs/shared/run_h/facts/facts-b02-c1/tt0065842.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0065842.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 7 DE use{not_applicable; none} → DE,DY | not_stated: subject DE, consent unaware; action 14 DE use{not_applicable; none} → PK | evade,protect: subject PK, consent unaware)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 DE+IN use{biologic; disease} → CZ | know: subject CZ, consent no_one, harmed; action 7 DE use{not_applicable; none} → DE,DY | not_stated: subject DY, consent no_one)
- tt0074851 — The Man Who Fell to Earth — dossier `runs/shared/run_h/dossiers/tt0074851.md`; enrichment `runs/shared/run_h/dossiers/tt0074851.enrichment.md`; facts `runs/shared/run_h/facts/facts-b02-c1/tt0074851.facts.json`; tagger `runs/shared/run_h/tags/tags-b01-c1/tt0074851.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0086978 — Blind Date — dossier `runs/shared/run_h/dossiers/tt0086978.md`; enrichment `runs/shared/run_h/dossiers/tt0086978.enrichment.md`; facts `runs/shared/run_h/facts/facts-b03-c1/tt0086978.facts.json`; tagger `runs/shared/run_h/tags/tags-b02-c1/tt0086978.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 4 ST care{not_applicable; none} → JN | heal,know: subject JN, consent agreed, harmed)
- tt0094962 — The Dead Next Door — dossier `runs/shared/run_h/dossiers/tt0094962.md`; enrichment `runs/shared/run_h/dossiers/tt0094962.enrichment.md`; facts `runs/shared/run_h/facts/facts-b04-c1/tt0094962.facts.json`; tagger `runs/shared/run_h/tags/tags-b02-c1/tt0094962.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 11 MO+FR create{engineering; disease} → NS | heal,contain)
    - `hereditary_disease`: tagger no, rule yes (basis: action 11 MO+FR create{engineering; disease} → NS | heal,contain)
    - `gene_therapy`: tagger no, rule yes (basis: action 13 MO care{biologic; disease} → ME | heal,know; action 20 SA care{biologic; disease} → LM,HU | heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 7 MO+FR use{not_applicable; none} → ZO,VX | know: subject ZO, consent no_one, harmed; action 7 MO+FR use{not_applicable; none} → ZO,VX | know: subject VX, consent no_one, harmed; action 12 RA+KU use{not_applicable; none} → JA,JO | know: subject JA, consent no_one, harmed; action 12 RA+KU use{not_applicable; none} → JA,JO | know: subject JO, consent not_applicable, harmed; action 13 MO care{biologic; disease} → ME | heal,know: subject ME, consent not_stated, harmed; action 20 SA care{biologic; disease} → LM,HU | heal: subject LM, consent not_stated, harmed; action 20 SA care{biologic; disease} → LM,HU | heal: subject HU, consent not_applicable, harmed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_h/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_h/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
