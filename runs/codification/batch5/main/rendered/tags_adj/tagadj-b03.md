You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0190273 — Blood — dossier `works/dossiers/tt0190273.md`; enrichment `works/dossiers/tt0190273.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b06-c1/tt0190273.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0190273.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 DY create{engineering; ability,disease} → LX | heal,shape_heredity,material)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 DY create{engineering; ability,disease} → LX | heal,shape_heredity,material; action 2 not_stated halt{engineering; ability,disease} → PE | not_stated)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0239496 — Jack Frost 2: Revenge of the Mutant Killer Snowman — dossier `works/dossiers/tt0239496.md`; enrichment `works/dossiers/tt0239496.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b07-c1/tt0239496.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b04-c1/tt0239496.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 16 SA damage{none; disease} → JF | protect; participant SA genetic_status disease_variant)
    - `human_experimentation`: tagger no, rule yes (basis: action 5 FB discover{molecular_test; whole_genome} → JF,KG | know: subject JF, consent no_one; action 6 FB modify{unexplained; ability} → JF | know: subject JF, consent no_one)
- tt0284145 — Generator Gawl — dossier `works/dossiers/tt0284145.md`; enrichment `works/dossiers/tt0284145.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b22-c1/tt0284145.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b14-c1/tt0284145.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 23 RS confine{not_applicable; none} → GA | acquire (by_heredity))
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)
- tt0290102 — WW 3 — dossier `works/dossiers/tt0290102.md`; enrichment `works/dossiers/tt0290102.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b07-c1/tt0290102.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b04-c1/tt0290102.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 6 CD discover{molecular_test; disease,origin} → VI,KV | identify; action 18 FB+LA halt{engineering; disease} → VI,SK | protect,contain)
    - `predictive_testing`: tagger no, rule yes (basis: action 6 CD discover{molecular_test; disease,origin} → VI,KV | identify)
- tt0338470 — Sumuru — dossier `works/dossiers/tt0338470.md`; enrichment `works/dossiers/tt0338470.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b08-c1/tt0338470.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b04-c1/tt0338470.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 AD discover{molecular_test; disease,fertility} → SU,WI,KH | identify)
    - `predictive_testing`: tagger no, rule yes (basis: action 4 AD discover{molecular_test; disease,fertility} → SU,WI,KH | identify)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime exceptional; access imposed)
- tt0359013 — Blade: Trinity — dossier `works/dossiers/tt0359013.md`; enrichment `works/dossiers/tt0359013.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b08-c1/tt0359013.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b04-c1/tt0359013.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 VX modify{engineering; ability,whole_genome} → DG | enhance,know: subject DG, consent no_one)
- tt0404977 — Battle for the Lost Planet — dossier `works/dossiers/tt0404977.md`; enrichment `works/dossiers/tt0404977.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b02-c1/tt0404977.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0404977.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0429416 — Project ARMS — dossier `works/dossiers/tt0429416.md`; enrichment `works/dossiers/tt0429416.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b24-c1/tt0429416.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b16-c1/tt0429416.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 12 BM+SH create{selection,assisted_reproduction; ability} → AT,GC | shape_heredity,weapon; action 15 SC+EG create{engineering; ability} → EX | enhance,shape_heredity; action 25 KL argue{not_applicable; none} → IR,AT | shape_heredity; action 12 BM+SH create{selection,assisted_reproduction; ability} → AT,GC | shape_heredity,weapon (selection for a population))
    - `donor_conception`: tagger no, rule yes (basis: action 12 BM+SH create{selection,assisted_reproduction; ability} → AT,GC | shape_heredity,weapon (third-party source GC))
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0434694 — Mobile Suit Gundam SEED Destiny — dossier `works/dossiers/tt0434694.md`; enrichment `works/dossiers/tt0434694.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b25-c1/tt0434694.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b17-c1/tt0434694.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 6 PL prevent{molecular_test; fertility} → GD,TG,NC | reproduce)
    - `dystopia`: tagger no, rule yes (basis: time far_future; regime normalised, access imposed)
- tt0437498 — Swarmed — dossier `works/dossiers/tt0437498.md`; enrichment `works/dossiers/tt0437498.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b09-c1/tt0437498.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0437498.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 KH use{not_applicable; none} → WS | know: subject WS, consent no_one, harmed; action 2 KH modify{mutagenesis; behaviour,ability} → WS | know: subject WS, consent no_one; action 5 QQ modify{mutagenesis; behaviour,ability} → SW,QU | protect: subject SW, consent no_one, harmed; action 5 QQ modify{mutagenesis; behaviour,ability} → SW,QU | protect: subject QU, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
