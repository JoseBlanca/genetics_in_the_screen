You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_k/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0055058 — Konga — dossier `runs/shared/run_k/dossiers/tt0055058.md`; enrichment `runs/shared/run_k/dossiers/tt0055058.enrichment.md`; facts `runs/shared/run_k/facts/facts-b01-c1/tt0055058.facts.json`; tagger `runs/shared/run_k/tags/tags-b01-c1/tt0055058.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger no, rule yes (basis: action 1 TA discover{biologic,mutagenesis; appearance} → KG | know; action 5 DE+MG use{biologic,mutagenesis; appearance,behaviour} → KO | know,prove,mastery; action 6 DE modify{biologic,mutagenesis; appearance,behaviour} → KO | prove,mastery,control; action 17 MG modify{biologic,mutagenesis; appearance} → KO | not_stated)
- tt0063442 — Planet of the Apes — dossier `runs/shared/run_k/dossiers/tt0063442.md`; enrichment `runs/shared/run_k/dossiers/tt0063442.enrichment.md`; facts `runs/shared/run_k/facts/facts-b02-c1/tt0063442.facts.json`; tagger `runs/shared/run_k/tags/tags-b01-c1/tt0063442.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0070531 — Phase IV — dossier `runs/shared/run_k/dossiers/tt0070531.md`; enrichment `runs/shared/run_k/dossiers/tt0070531.enrichment.md`; facts `runs/shared/run_k/facts/facts-b02-c1/tt0070531.facts.json`; tagger `runs/shared/run_k/tags/tags-b01-c1/tt0070531.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 HU damage{not_applicable; none} → AN | know: subject AN, consent not_applicable, harmed; action 9 HU use{not_applicable; none} → AN | know,control: subject AN, consent not_applicable, harmed; action 14 LE use{not_applicable; none} → AN | know,inform: subject AN, consent not_applicable)
- tt0075425 — Where Adam Stood — dossier `runs/shared/run_k/dossiers/tt0075425.md`; enrichment `runs/shared/run_k/dossiers/tt0075425.enrichment.md`; facts `runs/shared/run_k/facts/facts-b02-c1/tt0075425.facts.json`; tagger `runs/shared/run_k/tags/tags-b01-c1/tt0075425.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 GO use{not_applicable; none} → MO | know: subject MO, consent not_applicable)
- tt0078350 — The Swarm — dossier `runs/shared/run_k/dossiers/tt0078350.md`; enrichment `runs/shared/run_k/dossiers/tt0078350.enrichment.md`; facts `runs/shared/run_k/facts/facts-b03-c1/tt0078350.facts.json`; tagger `runs/shared/run_k/tags/tags-b02-c1/tt0078350.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 22 KR use{not_applicable; none} → KR | know,heal: subject KR, consent agreed, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 20 KR use{not_applicable; none} → RB | know: subject RB, consent no_one, harmed)
- tt0080715 — The Falls — dossier `runs/shared/run_k/dossiers/tt0080715.md`; enrichment `runs/shared/run_k/dossiers/tt0080715.enrichment.md`; facts `runs/shared/run_k/facts/facts-b03-c1/tt0080715.facts.json`; tagger `runs/shared/run_k/tags/tags-b02-c1/tt0080715.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 AF use{not_applicable; none} → PL,BI | know: subject PL, consent not_applicable; action 3 AF use{not_applicable; none} → PL,BI | know: subject BI, consent not_applicable)
- tt0081229 — Night of the Demon — dossier `runs/shared/run_k/dossiers/tt0081229.md`; enrichment `runs/shared/run_k/dossiers/tt0081229.enrichment.md`; facts `runs/shared/run_k/facts/facts-b04-c1/tt0081229.facts.json`; tagger `runs/shared/run_k/tags/tags-b02-c1/tt0081229.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 3 MC prevent{none; ancestry} → WA,BB | evade)
- tt0091415 — Link — dossier `runs/shared/run_k/dossiers/tt0091415.md`; enrichment `runs/shared/run_k/dossiers/tt0091415.enrichment.md`; facts `runs/shared/run_k/facts/facts-b04-c1/tt0091415.facts.json`; tagger `runs/shared/run_k/tags/tags-b02-c1/tt0091415.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 8 PH use{not_applicable; none} → JC,IM | know,prove: subject JC, consent not_stated)
- tt0095243 — Gorillas in the Mist — dossier `runs/shared/run_k/dossiers/tt0095243.md`; enrichment `runs/shared/run_k/dossiers/tt0095243.enrichment.md`; facts `runs/shared/run_k/facts/facts-b04-c1/tt0095243.facts.json`; tagger `runs/shared/run_k/tags/tags-b02-c1/tt0095243.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 4 FO use{not_applicable; none} → GO,DG,FO | know,bond: subject FO, consent not_applicable)
    - `animal_experimentation`: tagger no, rule yes (basis: action 4 FO use{not_applicable; none} → GO,DG,FO | know,bond: subject GO, consent not_applicable; action 4 FO use{not_applicable; none} → GO,DG,FO | know,bond: subject DG, consent not_applicable)
- tt0096010 — Oil Gobblers — dossier `runs/shared/run_k/dossiers/tt0096010.md`; enrichment `runs/shared/run_k/dossiers/tt0096010.enrichment.md`; facts `runs/shared/run_k/facts/facts-b05-c1/tt0096010.facts.json`; tagger `runs/shared/run_k/tags/tags-b03-c1/tt0096010.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_k/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_k/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
