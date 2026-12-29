You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_p/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0053177 — Poem of the Sea — dossier `runs/shared/run_p/dossiers/tt0053177.md`; enrichment `runs/shared/run_p/dossiers/tt0053177.enrichment.md`; facts `runs/shared/run_p/facts/facts-b01-c1/tt0053177.facts.json`; tagger `runs/shared/run_p/tags/tags-b01-c1/tt0053177.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt0064875 — Rascal — dossier `runs/shared/run_p/dossiers/tt0064875.md`; enrichment `runs/shared/run_p/dossiers/tt0064875.enrichment.md`; facts `runs/shared/run_p/facts/facts-b02-c1/tt0064875.facts.json`; tagger `runs/shared/run_p/tags/tags-b01-c1/tt0064875.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can the wildness be trained out of the raccoon?')
- tt0075620 — The Bees — dossier `runs/shared/run_p/dossiers/tt0075620.md`; enrichment `runs/shared/run_p/dossiers/tt0075620.enrichment.md`; facts `runs/shared/run_p/facts/facts-b03-c1/tt0075620.facts.json`; tagger `runs/shared/run_p/tags/tags-b02-c1/tt0075620.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 13 NO use{mutagenesis; behaviour} → BN | know,protect: subject BN, consent not_applicable; action 14 HM+SA use{not_applicable; none} → BN | know: subject BN, consent not_applicable; action 15 HM+NO use{not_applicable; none} → BN | know,contain: subject BN, consent not_applicable, harmed; action 16 NO modify{mutagenesis,evolution; intelligence,behaviour} → BN | know,protect: subject BN, consent no_one)
- tt0076937 — Yeti: Giant of the 20th Century — dossier `runs/shared/run_p/dossiers/tt0076937.md`; enrichment `runs/shared/run_p/dossiers/tt0076937.enrichment.md`; facts `runs/shared/run_p/facts/facts-b03-c1/tt0076937.facts.json`; tagger `runs/shared/run_p/tags/tags-b02-c1/tt0076937.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 4 WA+CC+JA care{not_applicable; none} → YE | know,heal: subject YE, consent no_one)
- tt0097371 — Food of the Gods II — dossier `runs/shared/run_p/dossiers/tt0097371.md`; enrichment `runs/shared/run_p/dossiers/tt0097371.enrichment.md`; facts `runs/shared/run_p/facts/facts-b05-c1/tt0097371.facts.json`; tagger `runs/shared/run_p/tags/tags-b03-c1/tt0097371.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 19 DE use{not_applicable; none} → AN,DE,NE | know,acquire: subject DE, consent unaware, harmed; action 19 DE use{not_applicable; none} → AN,DE,NE | know,acquire: subject NE, consent unaware, harmed)
- tt0105298 — Running Wild — dossier `runs/shared/run_p/dossiers/tt0105298.md`; enrichment `runs/shared/run_p/dossiers/tt0105298.enrichment.md`; facts `runs/shared/run_p/facts/facts-b05-c1/tt0105298.facts.json`; tagger `runs/shared/run_p/tags/tags-b03-c1/tt0105298.tags.json`
    - `based_on_true_story`: tagger no, rule yes (basis: based_on_real_events dramatised_real)
- tt0114372 — A Season of Hope — dossier `runs/shared/run_p/dossiers/tt0114372.md`; enrichment `runs/shared/run_p/dossiers/tt0114372.enrichment.md`; facts `runs/shared/run_p/facts/facts-b06-c1/tt0114372.facts.json`; tagger `runs/shared/run_p/tags/tags-b03-c1/tt0114372.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (nature_practice))
- tt0116329 — Fly Away Home — dossier `runs/shared/run_p/dossiers/tt0116329.md`; enrichment `runs/shared/run_p/dossiers/tt0116329.enrichment.md`; facts `runs/shared/run_p/facts/facts-b06-c1/tt0116329.facts.json`; tagger `runs/shared/run_p/tags/tags-b03-c1/tt0116329.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 6 TH use{not_applicable; none} → GE | know,preserve: subject GE, consent not_applicable)
- tt0302739 — The Lost World — dossier `runs/shared/run_p/dossiers/tt0302739.md`; enrichment `runs/shared/run_p/dossiers/tt0302739.enrichment.md`; facts `runs/shared/run_p/facts/facts-b10-c1/tt0302739.facts.json`; tagger `runs/shared/run_p/tags/tags-b05-c1/tt0302739.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0421672 — Biotheraphy — dossier `runs/shared/run_p/dossiers/tt0421672.md`; enrichment `runs/shared/run_p/dossiers/tt0421672.enrichment.md`; facts `runs/shared/run_p/facts/facts-b11-c1/tt0421672.facts.json`; tagger `runs/shared/run_p/tags/tags-b06-c1/tt0421672.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 HI+DA use{not_applicable; none} → AN | know: subject AN, consent not_applicable)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_p/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_p/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
