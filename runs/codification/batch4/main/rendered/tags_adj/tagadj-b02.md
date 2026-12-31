You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0087660 — Macross: Do You Remember Love? — dossier `works/dossiers/tt0087660.md`; enrichment `works/dossiers/tt0087660.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b04-c1/tt0087660.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b02-c1/tt0087660.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether beings made only to fight can be anything else')
- tt0094668 — Appleseed — dossier `works/dossiers/tt0094668.md`; enrichment `works/dossiers/tt0094668.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b05-c1/tt0094668.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0094668.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `dna_identification`: tagger no, rule yes (basis: action 10 CN use{molecular_test; identity} → HI,GA | control)
- tt0095525 — Light Years — dossier `works/dossiers/tt0095525.md`; enrichment `works/dossiers/tt0095525.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b05-c1/tt0095525.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0095525.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
    - `dystopia`: tagger yes, rule no (basis: time other_world; regime normalised; access universal)
- tt0096063 — Search and Destroy — dossier `works/dossiers/tt0096063.md`; enrichment `works/dossiers/tt0096063.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b05-c1/tt0096063.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0096063.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 11 none modify{spontaneous; ability} → VI | not_applicable)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 SC use{biologic; behaviour} → LA | know,weapon: subject LA, consent no_one, harmed)
- tt0096425 — Watchers — dossier `works/dossiers/tt0096425.md`; enrichment `works/dossiers/tt0096425.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b05-c1/tt0096425.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0096425.tags.json`
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0098321 — Shocking Dark — dossier `works/dossiers/tt0098321.md`; enrichment `works/dossiers/tt0098321.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b06-c1/tt0098321.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0098321.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0099701 — The Rift — dossier `works/dossiers/tt0099701.md`; enrichment `works/dossiers/tt0099701.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b06-c1/tt0099701.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0099701.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0102800 — Robot Jox — dossier `works/dossiers/tt0102800.md`; enrichment `works/dossiers/tt0102800.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b06-c1/tt0102800.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0102800.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 6 LP use{engineering; ability} → FJ | shape_heredity)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can the best fighter be bred?')
- tt0109078 — Alien Nation: Dark Horizon — dossier `works/dossiers/tt0109078.md`; enrichment `works/dossiers/tt0109078.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b07-c1/tt0109078.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0109078.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 FS damage{biologic; disease} → SU,EM | weapon; action 6 PU free{biologic; disease} → VI,NC | weapon)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0112173 — Space: Above and Beyond — dossier `works/dossiers/tt0112173.md`; enrichment `works/dossiers/tt0112173.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b19-c1/tt0112173.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b11-c1/tt0112173.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Tanks are lazy and uncaring, or what they do makes them')
    - `hereditary_disease`: tagger no, rule yes (basis: participant HA genetic_status disease_variant)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
