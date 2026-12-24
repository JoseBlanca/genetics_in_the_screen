You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0094074 — Superman IV: The Quest for Peace — dossier `works/dossiers/tt0094074.md`; enrichment `works/dossiers/tt0094074.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b05-c1/tt0094074.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt0094074.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger no, rule yes (basis: action 2 LU+LE create{engineering,mutagenesis; ability,behaviour} → NU,SU | weapon,mastery)
- tt0094929 — Curse II: The Bite — dossier `works/dossiers/tt0094929.md`; enrichment `works/dossiers/tt0094929.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b05-c1/tt0094929.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt0094929.tags.json`
    - `evolution`: tagger no, rule yes (basis: action 1 NT modify{mutagenesis,evolution; ability} → SN | not_stated)
- tt0097444 — Godzilla vs. Biollante — dossier `works/dossiers/tt0097444.md`; enrichment `works/dossiers/tt0097444.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b06-c1/tt0097444.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt0097444.tags.json`
    - `evolution`: tagger no, rule yes (basis: action 23 not_stated modify{evolution; ability,appearance} → BI | not_applicable)
- tt0101368 — Severed Ties — dossier `works/dossiers/tt0101368.md`; enrichment `works/dossiers/tt0101368.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b06-c1/tt0101368.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt0101368.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 10 HH create{engineering; behaviour,ability} → AM,PR | weapon (super-soldier))
    - `animal_experimentation`: tagger no, rule yes (basis: action 5 HH modify{engineering; ability,behaviour} → HH,KL,LZ | heal,know: subject LZ, consent not_stated; action 6 HH create{engineering; behaviour} → AR,HH,KL,LZ | heal: subject LZ, consent not_stated)
- tt0102709 — Primal Rage — dossier `works/dossiers/tt0102709.md`; enrichment `works/dossiers/tt0102709.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b05-c1/tt0102709.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt0102709.tags.json`
    - `gene_therapy`: tagger no, rule yes (basis: action 2 ET modify{biologic; behaviour} → BA | know,heal)
- tt0109057 — Ai City — dossier `works/dossiers/tt0109057.md`; enrichment `works/dossiers/tt0109057.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b04-c1/tt0109057.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0109057.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'do Ai's genes make her one with the Alloy')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 8 FR confine{none; ability} → AI | acquire (by_heredity))
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe AL (the Genetic Alloy (as Lai Lo Ching)): action 2 AL damage{biologic; whole_genome} → HU | not_applicable; action 11 AL damage{not_applicable; none} → LE | control; action 13 AL+KE damage{not_applicable; none} → AI | not_stated; action 16 AL damage{none; none} → AL | not_applicable)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0115641 — Beavis and Butt-Head Do America — dossier `works/dossiers/tt0115641.md`; enrichment `works/dossiers/tt0115641.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b06-c1/tt0115641.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt0115641.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 7 AT discover{molecular_test; kinship} → BE,BU,RO,K3 | identify)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 AR use{biologic; disease} → RC | know: subject RC, consent not_stated, harmed)
- tt0120786 — The Patriot — dossier `works/dossiers/tt0120786.md`; enrichment `works/dossiers/tt0120786.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b07-c1/tt0120786.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b04-c1/tt0120786.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 3 none modify{spontaneous; ability} → VIR | not_applicable)
    - `human_experimentation`: tagger no, rule yes (basis: action 13 WES+ANN use{not_applicable; none} → LT | know,heal: subject LT, consent not_stated)
- tt0126245 — Cloned — dossier `works/dossiers/tt0126245.md`; enrichment `works/dossiers/tt0126245.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b07-c1/tt0126245.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b04-c1/tt0126245.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 5 SKYE discover{inference,molecular_test; identity,kinship,origin} → CLONES,K_CLONES | know,identify)
- tt0158772 — Hades Project Zeorymer — dossier `works/dossiers/tt0158772.md`; enrichment `works/dossiers/tt0158772.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b19-c1/tt0158772.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b11-c1/tt0158772.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
