You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0155425 — Black Scorpion — dossier `works/dossiers/tt0155425.md`; enrichment `works/dossiers/tt0155425.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b19-c1/tt0155425.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b11-c1/tt0155425.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether a criminal brought back from death can be made another man'; AC-H1 'Darcy has her father's fighting nature, though she had said she was not like him')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 38 BS reject{none; identity} → DC | preserve (by_heredity))
- tt0158051 — Only Love — dossier `works/dossiers/tt0158051.md`; enrichment `works/dossiers/tt0158051.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b04-c1/tt0158051.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0158051.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 MH use{engineering; disease} → JO | know,heal; action 4 MH modify{engineering; disease} → JO,MH | heal; action 5 HP reveal{engineering; disease} → GT | inform; action 6 MH modify{engineering; disease} → PT | heal; action 8 MH modify{engineering; disease} → SI | heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 3 MH use{engineering; disease} → JO | know,heal: subject JO, consent not_stated; action 4 MH modify{engineering; disease} → JO,MH | heal: subject JO, consent not_stated; action 6 MH modify{engineering; disease} → PT | heal: subject PT, consent not_stated)
- tt0196764 — Moonchild — dossier `works/dossiers/tt0196764.md`; enrichment `works/dossiers/tt0196764.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b01-c1/tt0196764.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0196764.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime exceptional; access imposed)
- tt0201391 — Roswell — dossier `works/dossiers/tt0201391.md`; enrichment `works/dossiers/tt0201391.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b18-c1/tt0201391.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b10-c1/tt0201391.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger no, rule yes (basis: action 59 not_stated modify{unexplained; ability,behaviour} → MIC,MAX | not_applicable (genome changed with no design))
- tt0214677 — Evolution's Child — dossier `works/dossiers/tt0214677.md`; enrichment `works/dossiers/tt0214677.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b04-c1/tt0214677.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0214677.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'who is a child's real father')
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 MY use{molecular_test; whole_genome,disease} → BM | know,heal; action 6 BM transmit{assisted_reproduction; disease,ability,ancestry} → AD | not_applicable; action 8 CO+MY discover{molecular_test; disease} → AD,KD | know)
    - `predictive_testing`: tagger no, rule yes (basis: action 1 MY use{molecular_test; whole_genome,disease} → BM | know,heal; action 8 CO+MY discover{molecular_test; disease} → AD,KD | know)
- tt0224759 — Skyscraper Hunting — dossier `works/dossiers/tt0224759.md`; enrichment `works/dossiers/tt0224759.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b01-c1/tt0224759.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0224759.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Hijikata: his ASH genes against the memory and training he was given')
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0233298 — Batman Beyond: Return of the Joker — dossier `works/dossiers/tt0233298.md`; enrichment `works/dossiers/tt0233298.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b05-c1/tt0233298.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b03-c1/tt0233298.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 2 JK create{cloning,engineering; identity,whole_genome} → JC,JK,TD | replicate,mastery; action 14 TE halt{cloning,engineering; identity,whole_genome} → CH | protect)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0246834 — The Other Me — dossier `works/dossiers/tt0246834.md`; enrichment `works/dossiers/tt0246834.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b05-c1/tt0246834.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b03-c1/tt0246834.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 6 WI reject{none; identity} → TW | not_stated (by_heredity); action 9 CO+VI confine{none; identity} → WI | know,acquire (by_heredity))
- tt0251005 — Carnivore — dossier `works/dossiers/tt0251005.md`; enrichment `works/dossiers/tt0251005.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b05-c1/tt0251005.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b03-c1/tt0251005.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 WE use{not_applicable; none} → CV | control,weapon: subject CV, consent no_one)
- tt0278675 — Revelation — dossier `works/dossiers/tt0278675.md`; enrichment `works/dossiers/tt0278675.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b06-c1/tt0278675.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b03-c1/tt0278675.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what will make the cloned child: implanted genes or upbringing')

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
