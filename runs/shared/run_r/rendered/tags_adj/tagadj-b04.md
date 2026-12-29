You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_r/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (9), with the tags to decide:**
- tt4459156 — 55 Steps — dossier `runs/shared/run_r/dossiers/tt4459156.md`; enrichment `runs/shared/run_r/dossiers/tt4459156.enrichment.md`; facts `runs/shared/run_r/facts/facts-b16-c1/tt4459156.facts.json`; tagger `runs/shared/run_r/tags/tags-b08-c1/tt4459156.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
- tt4560970 — Showdown — dossier `runs/shared/run_r/dossiers/tt4560970.md`; enrichment `runs/shared/run_r/dossiers/tt4560970.enrichment.md`; facts `runs/shared/run_r/facts/facts-b17-c1/tt4560970.facts.json`; tagger `runs/shared/run_r/tags/tags-b09-c1/tt4560970.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 10 PO care{not_applicable; none} → LI,RY | heal,know: subject LI, consent not_stated; action 10 PO care{not_applicable; none} → LI,RY | heal,know: subject RY, consent not_stated)
- tt5017936 — Prodigy — dossier `runs/shared/run_r/dossiers/tt5017936.md`; enrichment `runs/shared/run_r/dossiers/tt5017936.enrichment.md`; facts `runs/shared/run_r/facts/facts-b17-c1/tt5017936.facts.json`; tagger `runs/shared/run_r/tags/tags-b09-c1/tt5017936.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'a born killer without feeling, or one who decides what she becomes')
- tt5580252 — The Mad Whale — dossier `runs/shared/run_r/dossiers/tt5580252.md`; enrichment `runs/shared/run_r/dossiers/tt5580252.enrichment.md`; facts `runs/shared/run_r/facts/facts-b17-c1/tt5580252.facts.json`; tagger `runs/shared/run_r/tags/tags-b09-c1/tt5580252.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 12 CA use{not_applicable; none} → KA,WO,ME | enhance,spectacle; action 15 PS use{not_applicable; none} → PS | enhance,spectacle)
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed (psychiatric))
- tt5877196 — Eden — dossier `runs/shared/run_r/dossiers/tt5877196.md`; enrichment `runs/shared/run_r/dossiers/tt5877196.enrichment.md`; facts `runs/shared/run_r/facts/facts-b17-c1/tt5877196.facts.json`; tagger `runs/shared/run_r/tags/tags-b09-c1/tt5877196.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 3 CL use{not_applicable; none} → EV | know: subject EV, consent coerced, harmed)
- tt6318608 — Nightwatch: Demons Are Forever — dossier `runs/shared/run_r/dossiers/tt6318608.md`; enrichment `runs/shared/run_r/dossiers/tt6318608.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt6318608.facts.json`; tagger `runs/shared/run_r/tags/tags-b09-c1/tt6318608.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'do killers' children become killers, and victims' children victims')
- tt7140738 — Falsettos — dossier `runs/shared/run_r/dossiers/tt7140738.md`; enrichment `runs/shared/run_r/dossiers/tt7140738.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt7140738.facts.json`; tagger `runs/shared/run_r/tags/tags-b09-c1/tt7140738.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'will Jason be gay like his father')
- tt7579446 — Tuscaloosa — dossier `runs/shared/run_r/dossiers/tt7579446.md`; enrichment `runs/shared/run_r/dossiers/tt7579446.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt7579446.facts.json`; tagger `runs/shared/run_r/tags/tags-b09-c1/tt7579446.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed (psychiatric))
- tt8907992 — The Girl on the Train — dossier `runs/shared/run_r/dossiers/tt8907992.md`; enrichment `runs/shared/run_r/dossiers/tt8907992.enrichment.md`; facts `runs/shared/run_r/facts/facts-b19-c1/tt8907992.facts.json`; tagger `runs/shared/run_r/tags/tags-b10-c1/tt8907992.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 6 MI reveal{molecular_test; kinship} → PT,SH | prove)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_r/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_r/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
