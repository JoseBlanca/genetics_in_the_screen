You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_r/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0043668 — I'll Never Forget You — dossier `runs/shared/run_r/dossiers/tt0043668.md`; enrichment `runs/shared/run_r/dossiers/tt0043668.enrichment.md`; facts `runs/shared/run_r/facts/facts-b01-c1/tt0043668.facts.json`; tagger `runs/shared/run_r/tags/tags-b01-c1/tt0043668.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
- tt0056428 — Der rote Rausch — dossier `runs/shared/run_r/dossiers/tt0056428.md`; enrichment `runs/shared/run_r/dossiers/tt0056428.enrichment.md`; facts `runs/shared/run_r/facts/facts-b01-c1/tt0056428.facts.json`; tagger `runs/shared/run_r/tags/tags-b01-c1/tt0056428.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is the murderer made by his illness or answerable for himself')
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt0067256 — The Case Is Closed, Forget It — dossier `runs/shared/run_r/dossiers/tt0067256.md`; enrichment `runs/shared/run_r/dossiers/tt0067256.enrichment.md`; facts `runs/shared/run_r/facts/facts-b02-c1/tt0067256.facts.json`; tagger `runs/shared/run_r/tags/tags-b01-c1/tt0067256.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt0080691 — The Inventor — dossier `runs/shared/run_r/dossiers/tt0080691.md`; enrichment `runs/shared/run_r/dossiers/tt0080691.enrichment.md`; facts `runs/shared/run_r/facts/facts-b03-c1/tt0080691.facts.json`; tagger `runs/shared/run_r/tags/tags-b02-c1/tt0080691.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
- tt0095689 — La mort mystérieuse de Nina Chéreau — dossier `runs/shared/run_r/dossiers/tt0095689.md`; enrichment `runs/shared/run_r/dossiers/tt0095689.enrichment.md`; facts `runs/shared/run_r/facts/facts-b05-c1/tt0095689.facts.json`; tagger `runs/shared/run_r/tags/tags-b03-c1/tt0095689.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt0095958 — Rampage — dossier `runs/shared/run_r/dossiers/tt0095958.md`; enrichment `runs/shared/run_r/dossiers/tt0095958.enrichment.md`; facts `runs/shared/run_r/facts/facts-b05-c1/tt0095958.facts.json`; tagger `runs/shared/run_r/tags/tags-b03-c1/tt0095958.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychiatric))
- tt0099173 — Brain Dead — dossier `runs/shared/run_r/dossiers/tt0099173.md`; enrichment `runs/shared/run_r/dossiers/tt0099173.enrichment.md`; facts `runs/shared/run_r/facts/facts-b05-c1/tt0099173.facts.json`; tagger `runs/shared/run_r/tags/tags-b03-c1/tt0099173.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychiatric))
- tt0106655 — Damini — dossier `runs/shared/run_r/dossiers/tt0106655.md`; enrichment `runs/shared/run_r/dossiers/tt0106655.enrichment.md`; facts `runs/shared/run_r/facts/facts-b06-c1/tt0106655.facts.json`; tagger `runs/shared/run_r/tags/tags-b03-c1/tt0106655.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt0114746 — 12 Monkeys — dossier `runs/shared/run_r/dossiers/tt0114746.md`; enrichment `runs/shared/run_r/dossiers/tt0114746.enrichment.md`; facts `runs/shared/run_r/facts/facts-b06-c1/tt0114746.facts.json`; tagger `runs/shared/run_r/tags/tags-b03-c1/tt0114746.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0120001 — Regeneration — dossier `runs/shared/run_r/dossiers/tt0120001.md`; enrichment `runs/shared/run_r/dossiers/tt0120001.enrichment.md`; facts `runs/shared/run_r/facts/facts-b06-c1/tt0120001.facts.json`; tagger `runs/shared/run_r/tags/tags-b03-c1/tt0120001.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
    - `based_on_true_story`: tagger yes, rule no (basis: based_on_real_events real_setting)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_r/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_r/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
