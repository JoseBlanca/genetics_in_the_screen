You are tags adjudicator tagadj-b08 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt2679042 — Hitman: Agent 47 — dossier `works/dossiers/tt2679042.md`; enrichment `works/dossiers/tt2679042.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b12-c1/tt2679042.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt2679042.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt3223980 — Unhuman — dossier `works/dossiers/tt3223980.md`; enrichment `works/dossiers/tt3223980.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b07-c1/tt3223980.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt3223980.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt3409208 — Within the Woods of Undead County — dossier `works/dossiers/tt3409208.md`; enrichment `works/dossiers/tt3409208.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b13-c1/tt3409208.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt3409208.tags.json`
    - `gene_therapy`: tagger no, rule yes (basis: action 4 DY+MM care{biologic; disease} → RE | heal)
- tt3457486 — Closer to God — dossier `works/dossiers/tt3457486.md`; enrichment `works/dossiers/tt3457486.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b12-c1/tt3457486.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt3457486.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 5 VR+TE modify{engineering; ability,intelligence} → EL | enhance,shape_heredity; action 16 VR argue{not_applicable; none} → PU,ID | shape_heredity,enhance)
    - `hereditary_disease`: tagger no, rule yes (basis: participant SP genetic_status disease_variant)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt3829266 — The Predator — dossier `works/dossiers/tt3829266.md`; enrichment `works/dossiers/tt3829266.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b14-c1/tt3829266.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt3829266.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 14 P2 use{none; intelligence} → RO | enhance,material)
    - `dna_identification`: tagger no, rule yes (basis: action 4 KE+SG discover{molecular_test; ancestry,whole_genome} → P1,K1 | know; action 5 KE reveal{molecular_test; ancestry} → CB,K1 | inform)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt4073682 — Grain — dossier `works/dossiers/tt4073682.md`; enrichment `works/dossiers/tt4073682.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b13-c1/tt4073682.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt4073682.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 13 not_stated modify{mutagenesis; fertility} → SE | food)
- tt4132692 — Between — dossier `works/dossiers/tt4132692.md`; enrichment `works/dossiers/tt4132692.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b29-c1/tt4132692.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b21-c1/tt4132692.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 CJ transmit{natural_reproduction; disease} → AD | not_applicable)
- tt4540422 — Truth, Lies and Consequences — dossier `works/dossiers/tt4540422.md`; enrichment `works/dossiers/tt4540422.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b13-c1/tt4540422.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt4540422.tags.json`
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
- tt6638240 — Evolution Rock — dossier `works/dossiers/tt6638240.md`; enrichment `works/dossiers/tt6638240.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b13-c1/tt6638240.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt6638240.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt8489330 — Double Decker! Doug & Kirill — dossier `works/dossiers/tt8489330.md`; enrichment `works/dossiers/tt8489330.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b30-c1/tt8489330.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b22-c1/tt8489330.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 12 JE care{mutagenesis; disease} → JE | heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 20 BC confine{none; ability} → KV,VA,DO | acquire,know (by_heredity))
    - `evolution`: tagger no, rule yes (basis: action 3 NK+BC+ES modify{mutagenesis,evolution; ability,appearance} → US | know,enhance; action 7 HG modify{mutagenesis,evolution; appearance} → HG | evade)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b08/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b08/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
