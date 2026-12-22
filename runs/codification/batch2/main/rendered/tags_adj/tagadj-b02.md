You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0109791 — Felidae — dossier `works/dossiers/tt0109791.md`; enrichment `works/dossiers/tt0109791.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0109791.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0109791.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `mutants`: tagger no, rule yes (basis: participant CL variant_origin new_mutation)
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: race_ethnicity))
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0112685 — Class of Nuke 'Em High Part 3: The Good, the Bad and the Subhumanoid — dossier `works/dossiers/tt0112685.md`; enrichment `works/dossiers/tt0112685.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0112685.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0112685.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 7 RO raise{not_applicable; none} → AD | shape_heredity; action 1 HO create{engineering,selection; behaviour,ability} → SB | labour (selection for a population))
    - `mutants`: tagger no, rule yes (basis: action 14 AD+DI modify{unexplained; whole_genome} → AD,DI | not_applicable (genome changed with no design))
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0114196 — Proteus — dossier `works/dossiers/tt0114196.md`; enrichment `works/dossiers/tt0114196.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0114196.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0114196.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 SH+SO+RS modify{engineering,evolution; lifespan,ability,appearance} → CH | know: subject CH, consent no_one)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0119961 — Body Armor — dossier `works/dossiers/tt0119961.md`; enrichment `works/dossiers/tt0119961.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0119961.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0119961.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `gene_therapy`: tagger no, rule yes (basis: action 12 SL care{biologic; disease} → CO | heal)
- tt0149027 — Soy leyenda — dossier `works/dossiers/tt0149027.md`; enrichment `works/dossiers/tt0149027.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b01-c1/tt0149027.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b01-c1/tt0149027.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `dystopia`: tagger no, rule yes (basis: time near_future; regime normalised, access imposed)
- tt0187738 — Blade II — dossier `works/dossiers/tt0187738.md`; enrichment `works/dossiers/tt0187738.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b08-c1/tt0187738.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt0187738.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 12 DA+DS+SC use{not_stated; ability} → BL | material,shape_heredity)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0218791 — Sherlock Holmes in the 22nd Century — dossier `works/dossiers/tt0218791.md`; enrichment `works/dossiers/tt0218791.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b17-c1/tt0218791.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b10-c1/tt0218791.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does the beast's altered body or his conduct make the monster?')
    - `human_experimentation`: tagger no, rule yes (basis: action 5 HG care{not_applicable; none} → HO | protect: subject HO, consent no_one; action 25 VM modify{engineering; ability} → VM | enhance,know: subject VM, consent deceived)
- tt0254814 — Ten Zan: The Ultimate Mission — dossier `works/dossiers/tt0254814.md`; enrichment `works/dossiers/tt0254814.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b05-c1/tt0254814.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b03-c1/tt0254814.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt0260136 — The Avenging Fist — dossier `works/dossiers/tt0260136.md`; enrichment `works/dossiers/tt0260136.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b08-c1/tt0260136.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0260136.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 2 FS create{engineering; ability} → NO,BE,TH | enhance,shape_heredity)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 7 CO confine{none; ability} → BE | acquire (by_heredity))
- tt0270688 — Teknolust — dossier `works/dossiers/tt0270688.md`; enrichment `works/dossiers/tt0270688.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b08-c1/tt0270688.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt0270688.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 8 RO care{biologic; sex} → RU,OL | preserve: subject RU, consent not_stated; action 8 RO care{biologic; sex} → RU,OL | preserve: subject OL, consent not_stated)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
