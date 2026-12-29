You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_r/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0143826 — Raptus — dossier `runs/shared/run_r/dossiers/tt0143826.md`; enrichment `runs/shared/run_r/dossiers/tt0143826.enrichment.md`; facts `runs/shared/run_r/facts/facts-b07-c1/tt0143826.facts.json`; tagger `runs/shared/run_r/tags/tags-b04-c1/tt0143826.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what makes a killer: blood and childhood, or his own debauchery')
- tt0180073 — Quills — dossier `runs/shared/run_r/dossiers/tt0180073.md`; enrichment `runs/shared/run_r/dossiers/tt0180073.enrichment.md`; facts `runs/shared/run_r/facts/facts-b07-c1/tt0180073.facts.json`; tagger `runs/shared/run_r/tags/tags-b04-c1/tt0180073.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
    - `based_on_true_story`: tagger yes, rule no (basis: based_on_real_events real_setting)
- tt0185371 — House on Haunted Hill — dossier `runs/shared/run_r/dossiers/tt0185371.md`; enrichment `runs/shared/run_r/dossiers/tt0185371.enrichment.md`; facts `runs/shared/run_r/facts/facts-b07-c1/tt0185371.facts.json`; tagger `runs/shared/run_r/tags/tags-b04-c1/tt0185371.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychiatric))
- tt0223154 — Dogra Magra — dossier `runs/shared/run_r/dossiers/tt0223154.md`; enrichment `runs/shared/run_r/dossiers/tt0223154.enrichment.md`; facts `runs/shared/run_r/facts/facts-b08-c1/tt0223154.facts.json`; tagger `runs/shared/run_r/tags/tags-b04-c1/tt0223154.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether an ancestor's madness, passed down the blood, made Ichiro a killer')
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed (psychiatric))
- tt0289765 — Red Dragon — dossier `runs/shared/run_r/dossiers/tt0289765.md`; enrichment `runs/shared/run_r/dossiers/tt0289765.enrichment.md`; facts `runs/shared/run_r/facts/facts-b08-c1/tt0289765.facts.json`; tagger `runs/shared/run_r/tags/tags-b04-c1/tt0289765.tags.json`
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
- tt0402249 — The Dark Hours — dossier `runs/shared/run_r/dossiers/tt0402249.md`; enrichment `runs/shared/run_r/dossiers/tt0402249.enrichment.md`; facts `runs/shared/run_r/facts/facts-b09-c1/tt0402249.facts.json`; tagger `runs/shared/run_r/tags/tags-b05-c1/tt0402249.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychiatric))
- tt0407236 — Lunacy — dossier `runs/shared/run_r/dossiers/tt0407236.md`; enrichment `runs/shared/run_r/dossiers/tt0407236.enrichment.md`; facts `runs/shared/run_r/facts/facts-b09-c1/tt0407236.facts.json`; tagger `runs/shared/run_r/tags/tags-b05-c1/tt0407236.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychiatric))
- tt0493451 — The Skeptic — dossier `runs/shared/run_r/dossiers/tt0493451.md`; enrichment `runs/shared/run_r/dossiers/tt0493451.enrichment.md`; facts `runs/shared/run_r/facts/facts-b10-c1/tt0493451.facts.json`; tagger `runs/shared/run_r/tags/tags-b05-c1/tt0493451.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 7 CO use{not_applicable; none} → SU,KE | know,prove: subject SU, consent not_stated)
- tt0684908 — Steeling the Show — dossier `runs/shared/run_r/dossiers/tt0684908.md`; enrichment `runs/shared/run_r/dossiers/tt0684908.enrichment.md`; facts `runs/shared/run_r/facts/facts-b11-c1/tt0684908.facts.json`; tagger `runs/shared/run_r/tags/tags-b06-c1/tt0684908.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt0780606 — Shock to the System — dossier `runs/shared/run_r/dossiers/tt0780606.md`; enrichment `runs/shared/run_r/dossiers/tt0780606.enrichment.md`; facts `runs/shared/run_r/facts/facts-b11-c1/tt0780606.facts.json`; tagger `runs/shared/run_r/tags/tags-b06-c1/tt0780606.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is being gay a choice that treatment can undo, or how a person is made')

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_r/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_r/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
