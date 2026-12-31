You are tags adjudicator tagadj-b05 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0668504 — The Underneath/Phantom Limb — dossier `works/dossiers/tt0668504.md`; enrichment `works/dossiers/tt0668504.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b05-c1/tt0668504.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0668504.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0706806 — Raven's Revenge — dossier `works/dossiers/tt0706806.md`; enrichment `works/dossiers/tt0706806.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b05-c1/tt0706806.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0706806.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 CO+AL free{biologic; disease} → VI,MU,DK,RV,TW | weapon,shape_heredity,acquire)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access imposed)
- tt0823333 — Blade: The Series — dossier `works/dossiers/tt0823333.md`; enrichment `works/dossiers/tt0823333.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b26-c1/tt0823333.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b18-c1/tt0823333.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 13 VO use{selection,biologic; disease} → VA,SW | weapon,material (selection for a population))
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does pure birth make the born vampires superior?'; AC-H1 'can the turned and the half-vampire master their predatory nature?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 13 VO use{selection,biologic; disease} → VA,SW | weapon,material; action 21 MA halt{engineering; disease,ancestry} → AL,AR | not_stated; action 28 MA+CS use{biologic; disease,ancestry} → AX | know,weapon; action 33 MA free{biologic; disease,ancestry} → VI,PB | weapon,control; action 35 BL free{biologic; disease,ancestry} → VI,PB,MA | weapon)
    - `dna_identification`: tagger no, rule yes (basis: action 22 SH+CF discover{molecular_test; ancestry,origin} → VI,KV | identify; action 30 CF reveal{molecular_test; ancestry,origin} → BL,SH,KV | inform)
- tt0844894 — Species: The Awakening — dossier `works/dossiers/tt0844894.md`; enrichment `works/dossiers/tt0844894.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b10-c1/tt0844894.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0844894.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 3 TO prevent{none; fertility} → MI | contain)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does the alien DNA decide what Miranda is, against her human upbringing and her will?')
- tt0984977 — Deadly Culture — dossier `works/dossiers/tt0984977.md`; enrichment `works/dossiers/tt0984977.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b10-c1/tt0984977.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0984977.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 9 NE+LY use{engineering; disease,ability} → NT,AM | know,weapon,heal; action 10 NE modify{engineering; disease,ability,behaviour} → NT | enhance,weapon,heal)
- tt1023500 — Doghouse — dossier `works/dossiers/tt1023500.md`; enrichment `works/dossiers/tt1023500.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b11-c1/tt1023500.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b06-c1/tt1023500.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt1025100 — Gemini Man — dossier `works/dossiers/tt1025100.md`; enrichment `works/dossiers/tt1025100.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b14-c1/tt1025100.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b07-c1/tt1025100.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt1039382 — Bitches — dossier `works/dossiers/tt1039382.md`; enrichment `works/dossiers/tt1039382.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b10-c1/tt1039382.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt1039382.tags.json`
    - `cloning`: tagger yes, rule no (basis: no action with technique cloning)
- tt1137996 — Anaconda 3: Offspring — dossier `works/dossiers/tt1137996.md`; enrichment `works/dossiers/tt1137996.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b11-c1/tt1137996.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b06-c1/tt1137996.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `gene_therapy`: tagger no, rule yes (basis: action 4 KA+HY modify{engineering; ability,appearance,fertility} → AN,QU | know,heal)
- tt11570202 — The Silent Sea — dossier `works/dossiers/tt11570202.md`; enrichment `works/dossiers/tt11570202.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b34-c1/tt11570202.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b26-c1/tt11570202.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 12 HN confine{none; ability} → L73 | contain,acquire (by_heredity))
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b05/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
