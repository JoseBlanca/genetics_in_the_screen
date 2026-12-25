You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_a/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0050718 — The Aztec Mummy — dossier `runs/shared/run_a/dossiers/tt0050718.md`; enrichment `runs/shared/run_a/dossiers/tt0050718.enrichment.md`; facts `runs/shared/run_a/facts/facts-b01-c1/tt0050718.facts.json`; tagger `runs/shared/run_a/tags/tags-b01-c1/tt0050718.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 3 AL+SE use{not_applicable; none} → FL | know,prove: subject FL, consent agreed, harmed)
- tt0097458 — Gross Anatomy — dossier `runs/shared/run_a/dossiers/tt0097458.md`; enrichment `runs/shared/run_a/dossiers/tt0097458.enrichment.md`; facts `runs/shared/run_a/facts/facts-b01-c1/tt0097458.facts.json`; tagger `runs/shared/run_a/tags/tags-b01-c1/tt0097458.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 2 DV care{not_applicable; none} → DV | enhance)
- tt0106450 — Body Melt — dossier `runs/shared/run_a/dossiers/tt0106450.md`; enrichment `runs/shared/run_a/dossiers/tt0106450.enrichment.md`; facts `runs/shared/run_a/facts/facts-b01-c1/tt0106450.facts.json`; tagger `runs/shared/run_a/tags/tags-b01-c1/tt0106450.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0109193 — The Babymaker: The Dr. Cecil Jacobson Story — dossier `runs/shared/run_a/dossiers/tt0109193.md`; enrichment `runs/shared/run_a/dossiers/tt0109193.enrichment.md`; facts `runs/shared/run_a/facts/facts-b02-c1/tt0109193.facts.json`; tagger `runs/shared/run_a/tags/tags-b01-c1/tt0109193.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is a father made by his sperm or by raising the child?')
- tt0251474 — What Makes a Family — dossier `runs/shared/run_a/dossiers/tt0251474.md`; enrichment `runs/shared/run_a/dossiers/tt0251474.enrichment.md`; facts `runs/shared/run_a/facts/facts-b02-c1/tt0251474.facts.json`; tagger `runs/shared/run_a/tags/tags-b01-c1/tt0251474.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is a mother made by blood or by raising the child?')
- tt0330251 — The L Word — dossier `runs/shared/run_a/dossiers/tt0330251.md`; enrichment `runs/shared/run_a/dossiers/tt0330251.enrichment.md`; facts `runs/shared/run_a/facts/facts-b08-c1/tt0330251.facts.json`; tagger `runs/shared/run_a/tags/tags-b05-c1/tt0330251.tags.json`
    - of this series, only the episodes that have a dossier are coded
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is the donor child Bette's family: blood or the choice to be its parents'; AC-H1 'whose child: the birth mother's by blood, or of both who conceived of it')
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 RO use{none; disease,appearance} → RO | reproduce)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 20 ME reject{none; kinship} → C1,BE | not_stated (by_heredity); social_axis: race_ethnicity, sex_gender)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal (psychological))
- tt0742351 — Werewolf — dossier `runs/shared/run_a/dossiers/tt0742351.md`; enrichment `runs/shared/run_a/dossiers/tt0742351.enrichment.md`; facts `runs/shared/run_a/facts/facts-b03-c1/tt0742351.facts.json`; tagger `runs/shared/run_a/tags/tags-b02-c1/tt0742351.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 7 DR use{not_applicable; none} → HO,LA | heal: subject HO, consent not_stated)
    - `animal_experimentation`: tagger no, rule yes (basis: action 7 DR use{not_applicable; none} → HO,LA | heal: subject LA, consent no_one)
- tt1143289 — Cupid — dossier `runs/shared/run_a/dossiers/tt1143289.md`; enrichment `runs/shared/run_a/dossiers/tt1143289.enrichment.md`; facts `runs/shared/run_a/facts/facts-b09-c1/tt1143289.facts.json`; tagger `runs/shared/run_a/tags/tags-b06-c1/tt1143289.tags.json`
    - of this series, only the episodes that have a dossier are coded
    - `donor_conception`: tagger yes, rule no (basis: no assisted reproduction with a third-party donor)
- tt1212436 — The Back-up Plan — dossier `runs/shared/run_a/dossiers/tt1212436.md`; enrichment `runs/shared/run_a/dossiers/tt1212436.enrichment.md`; facts `runs/shared/run_a/facts/facts-b03-c1/tt1212436.facts.json`; tagger `runs/shared/run_a/tags/tags-b02-c1/tt1212436.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'a donor's children: a stranger's, or the father's who chooses them')
- tt1280501 — The Necessities of Life — dossier `runs/shared/run_a/dossiers/tt1280501.md`; enrichment `runs/shared/run_a/dossiers/tt1280501.enrichment.md`; facts `runs/shared/run_a/facts/facts-b03-c1/tt1280501.facts.json`; tagger `runs/shared/run_a/tags/tags-b02-c1/tt1280501.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_a/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_a/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
