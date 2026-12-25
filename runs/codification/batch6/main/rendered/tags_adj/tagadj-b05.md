You are tags adjudicator tagadj-b05 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0805576 — Jar City — dossier `works/dossiers/tt0805576.md`; enrichment `works/dossiers/tt0805576.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b08-c1/tt0805576.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0805576.tags.json`
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
- tt0819018 — Nobody Expects the Spanish Inquisition — dossier `works/dossiers/tt0819018.md`; enrichment `works/dossiers/tt0819018.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b01-c1/tt0819018.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0819018.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 3 NO+DE prevent{none; disease} → PC | protect)
    - `dna_identification`: tagger no, rule yes (basis: action 13 DO reveal{inference,molecular_test; disease,ancestry} → NO,DE,KN | inform)
- tt0834714 — Cane and Able — dossier `works/dossiers/tt0834714.md`; enrichment `works/dossiers/tt0834714.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b08-c1/tt0834714.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0834714.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 2 none modify{spontaneous; whole_genome,disease} → CY,TW | not_applicable)
    - `hereditary_disease`: tagger no, rule yes (basis: participant CY genetic_status disease_variant)
- tt0942279 — Yahrzeit: Part 2 — dossier `works/dossiers/tt0942279.md`; enrichment `works/dossiers/tt0942279.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b09-c1/tt0942279.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b05-c1/tt0942279.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether blood decides what a person is and is worth')
    - `hereditary_disease`: tagger no, rule yes (basis: action 7 AB damage{none; disease} → GA | shape_heredity)
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: race_ethnicity, disability_health))
    - `human_experimentation`: tagger no, rule yes (basis: action 3 ME use{none; ancestry} → CH | know: subject CH, consent no_one, harmed)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt0960890 — Zombie Strippers — dossier `works/dossiers/tt0960890.md`; enrichment `works/dossiers/tt0960890.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b10-c1/tt0960890.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b05-c1/tt0960890.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 CH+WI use{biologic; ability} → TS | know,weapon: subject TS, consent coerced)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)
- tt1001526 — Megamind — dossier `works/dossiers/tt1001526.md`; enrichment `works/dossiers/tt1001526.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b11-c1/tt1001526.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt1001526.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 7 MM modify{engineering; ability} → HA | enhance,replicate: subject HA, consent unaware)
- tt1159984 — Dr. Jekyll and Mr. Hyde — dossier `works/dossiers/tt1159984.md`; enrichment `works/dossiers/tt1159984.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b10-c1/tt1159984.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b05-c1/tt1159984.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 14 JU rule{none; identity} → JK,HY | not_stated (by_heredity))
    - `human_experimentation`: tagger no, rule yes (basis: action 3 JK modify{unexplained; whole_genome,behaviour} → JK,HY | know: subject JK, consent agreed, harmed; action 3 JK modify{unexplained; whole_genome,behaviour} → JK,HY | know: subject HY, consent not_stated)
- tt11680642 — Pantheon — dossier `works/dossiers/tt11680642.md`; enrichment `works/dossiers/tt11680642.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b35-c1/tt11680642.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b27-c1/tt11680642.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 2 RE+CD+VL+PO+LO raise{upbringing; intelligence,behaviour} → CA | replicate,shape_heredity; action 5 RE+RB+VL+PO+LO raise{upbringing; intelligence,behaviour} → CA | replicate,shape_heredity)
    - `donor_conception`: tagger no, rule yes (basis: action 1 LB+LO create{cloning,assisted_reproduction; whole_genome,intelligence} → CA,HO | replicate,labour (third-party source HO))
    - `genetic_discrimination`: tagger no, rule yes (basis: action 20 PO+LO confine{none; identity} → CA,MK | acquire,contain (by_heredity))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt1181919 — 20th Century Boys 3: Redemption — dossier `works/dossiers/tt1181919.md`; enrichment `works/dossiers/tt1181919.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b10-c1/tt1181919.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b05-c1/tt1181919.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is Kanna the devil's child or the child of those who raised her?')
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)
- tt1188729 — Pandorum — dossier `works/dossiers/tt1188729.md`; enrichment `works/dossiers/tt1188729.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b10-c1/tt1188729.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b05-c1/tt1188729.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 MP modify{biologic,evolution; ability} → PS,AW | enhance,shape_heredity)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b05/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
