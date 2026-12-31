You are tags adjudicator tagadj-b08 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (3), with the tags to decide:**
- tt6172666 — Avengers of Justice: Farce Wars — dossier `works/dossiers/tt6172666.md`; enrichment `works/dossiers/tt6172666.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b14-c1/tt6172666.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b07-c1/tt6172666.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 1 DJ+LL confine{none; ability} → LU | acquire,weapon (by_heredity))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt7588054 — Roswell, New Mexico — dossier `works/dossiers/tt7588054.md`; enrichment `works/dossiers/tt7588054.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b31-c1/tt7588054.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b23-c1/tt7588054.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `predictive_testing`: tagger no, rule yes (basis: action 42 LIZ use{molecular_test; disease} → MAX,NOA | know,heal; action 97 LIZ+SHV discover{molecular_test; ability} → MIC,KVIR | know,heal; action 110 LIZ use{molecular_test; ability} → MAX | replicate,weapon; action 118 LIZ discover{molecular_test; ability,ancestry} → TEZ,REN,KTEZ | identify,know)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt9686194 — War of the Worlds — dossier `works/dossiers/tt9686194.md`; enrichment `works/dossiers/tt9686194.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b33-c1/tt9686194.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b25-c1/tt9686194.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 30 BW prevent{none; ancestry,disease} → EM,IN,HU,BW | protect)
    - `predictive_testing`: tagger no, rule yes (basis: action 9 BW discover{molecular_test,inference; disease,ancestry,kinship} → IN,KMUT | know,weapon; action 10 BW reveal{molecular_test,inference; disease} → ZO,TG,KMUT | inform,weapon; action 14 BW discover{molecular_test; ancestry,kinship,disease} → EM,KEM | know,identify; action 15 BW reveal{molecular_test; ancestry,kinship,disease} → ZO,TG,KEM | inform)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b08/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b08/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
