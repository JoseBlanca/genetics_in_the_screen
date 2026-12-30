You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_u/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (9), with the tags to decide:**
- tt0259711 — Vanilla Sky — dossier `runs/shared/run_u/dossiers/tt0259711.md`; enrichment `runs/shared/run_u/dossiers/tt0259711.enrichment.md`; facts `runs/shared/run_u/facts/facts-b06-c1/tt0259711.facts.json`; tagger `runs/shared/run_u/tags/tags-b03-c1/tt0259711.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 7 LE care{not_applicable; none} → DA | relieve: subject DA, consent agreed, harmed)
- tt0425395 — Relative Strangers — dossier `runs/shared/run_u/dossiers/tt0425395.md`; enrichment `runs/shared/run_u/dossiers/tt0425395.enrichment.md`; facts `runs/shared/run_u/facts/facts-b07-c1/tt0425395.facts.json`; tagger `runs/shared/run_u/tags/tags-b04-c1/tt0425395.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 13 RC prevent{none; behaviour,disease} → FC,EN | shape_heredity)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 FM+AM transmit{natural_reproduction; disease,behaviour} → RC | not_applicable; action 13 RC prevent{none; behaviour,disease} → FC,EN | shape_heredity; action 18 RC+EN transmit{natural_reproduction; behaviour,disease} → BB | reproduce; participant RC genetic_status disease_variant; participant FM genetic_status disease_variant; participant AM genetic_status disease_variant)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 10 RC reject{none; behaviour,ancestry} → FM,AM | evade (by_heredity); social_axis: class)
- tt0508907 — The Red Room — dossier `runs/shared/run_u/dossiers/tt0508907.md`; enrichment `runs/shared/run_u/dossiers/tt0508907.enrichment.md`; facts `runs/shared/run_u/facts/facts-b08-c1/tt0508907.facts.json`; tagger `runs/shared/run_u/tags/tags-b04-c1/tt0508907.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can conditioning make a killer of someone, or does the self hold out')
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0882755 — One, Two, Many — dossier `runs/shared/run_u/dossiers/tt0882755.md`; enrichment `runs/shared/run_u/dossiers/tt0882755.enrichment.md`; facts `runs/shared/run_u/facts/facts-b09-c1/tt0882755.facts.json`; tagger `runs/shared/run_u/tags/tags-b05-c1/tt0882755.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'why Thomas cheats: his childhood or plain lust')
- tt12883470 — Valentines Date — dossier `runs/shared/run_u/dossiers/tt12883470.md`; enrichment `runs/shared/run_u/dossiers/tt12883470.enrichment.md`; facts `runs/shared/run_u/facts/facts-b11-c1/tt12883470.facts.json`; tagger `runs/shared/run_u/tags/tags-b06-c1/tt12883470.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt1311082 — The Pit and the Pendulum — dossier `runs/shared/run_u/dossiers/tt1311082.md`; enrichment `runs/shared/run_u/dossiers/tt1311082.enrichment.md`; facts `runs/shared/run_u/facts/facts-b11-c1/tt1311082.facts.json`; tagger `runs/shared/run_u/tags/tags-b06-c1/tt1311082.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt1591622 — 10½ — dossier `runs/shared/run_u/dossiers/tt1591622.md`; enrichment `runs/shared/run_u/dossiers/tt1591622.enrichment.md`; facts `runs/shared/run_u/facts/facts-b12-c1/tt1591622.facts.json`; tagger `runs/shared/run_u/tags/tags-b06-c1/tt1591622.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychological))
- tt3726704 — Experimenter — dossier `runs/shared/run_u/dossiers/tt3726704.md`; enrichment `runs/shared/run_u/dossiers/tt3726704.enrichment.md`; facts `runs/shared/run_u/facts/facts-b15-c1/tt3726704.facts.json`; tagger `runs/shared/run_u/tags/tags-b08-c1/tt3726704.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what makes people harm others on orders: the situation or their own will')
- tt4659186 — Hollander's Woods — dossier `runs/shared/run_u/dossiers/tt4659186.md`; enrichment `runs/shared/run_u/dossiers/tt4659186.enrichment.md`; facts `runs/shared/run_u/facts/facts-b16-c1/tt4659186.facts.json`; tagger `runs/shared/run_u/tags/tags-b08-c1/tt4659186.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_u/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_u/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
