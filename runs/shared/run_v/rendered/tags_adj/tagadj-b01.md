You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/run_v/rules/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/run_v/rules/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_v/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (4), with the tags to decide:**
- tt0053200 — A Question of Infidelity — dossier `runs/shared/run_v/dossiers/tt0053200.md`; enrichment `runs/shared/run_v/dossiers/tt0053200.enrichment.md`; facts `runs/shared/run_v/facts/facts-b01-c1/tt0053200.facts.json`; tagger `runs/shared/run_v/tags/tags-b01-c1/tt0053200.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether blood, or his consent and acceptance, makes Mark the child's father')
- tt0074475 — Embryo — dossier `runs/shared/run_v/dossiers/tt0074475.md`; enrichment `runs/shared/run_v/dossiers/tt0074475.enrichment.md`; facts `runs/shared/run_v/facts/facts-b01-c1/tt0074475.facts.json`; tagger `runs/shared/run_v/tags/tags-b01-c1/tt0074475.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 HO use{not_applicable; none} → PU | know: subject PU, consent no_one)
- tt10096842 — False Positive — dossier `runs/shared/run_v/dossiers/tt10096842.md`; enrichment `runs/shared/run_v/dossiers/tt10096842.enrichment.md`; facts `runs/shared/run_v/facts/facts-b02-c1/tt10096842.facts.json`; tagger `runs/shared/run_v/tags/tags-b01-c1/tt10096842.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 HI create{assisted_reproduction,selection; whole_genome} → PC,PT,HI | shape_heredity,reproduce; action 2 HI create{assisted_reproduction,selection; whole_genome} → BO,WE,LU,HI,AD | shape_heredity,reproduce; action 4 HI argue{not_applicable; none} → LU,AD,PR | shape_heredity; action 6 HI prevent{selection; sex} → WE,LU | shape_heredity; action 1 HI create{assisted_reproduction,selection; whole_genome} → PC,PT,HI | shape_heredity,reproduce (selection for a population))
    - `predictive_testing`: tagger no, rule yes (basis: action 1 HI create{assisted_reproduction,selection; whole_genome} → PC,PT,HI | shape_heredity,reproduce (selection); action 2 HI create{assisted_reproduction,selection; whole_genome} → BO,WE,LU,HI,AD | shape_heredity,reproduce (selection); action 21 LU halt{assisted_reproduction,selection; whole_genome} → VI,HI | punish (selection))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt12923632 — Dead Ringers — dossier `runs/shared/run_v/dossiers/tt12923632.md`; enrichment `runs/shared/run_v/dossiers/tt12923632.enrichment.md`; facts `runs/shared/run_v/facts/facts-b02-c1/tt12923632.facts.json`; tagger `runs/shared/run_v/tags/tags-b01-c1/tt12923632.tags.json`
    - `donor_conception`: tagger no, rule yes (basis: action 14 EL create{not_applicable; none} → E58,TO,BE | reproduce,know (third-party source TO); action 14 EL create{not_applicable; none} → E58,TO,BE | reproduce,know (third-party source BE))
    - `human_experimentation`: tagger no, rule yes (basis: action 3 EL use{not_applicable; none} → E16 | know: subject E16, consent no_one; action 12 EL create{not_applicable; none} → LS,LE | reproduce,know: subject LE, consent not_stated; action 14 EL create{not_applicable; none} → E58,TO,BE | reproduce,know: subject TO, consent deceived; action 14 EL create{not_applicable; none} → E58,TO,BE | reproduce,know: subject BE, consent unaware; action 22 EL create{not_applicable; none} → FE,BE | reproduce: subject BE, consent unaware)
    - `animal_experimentation`: tagger no, rule yes (basis: action 9 EL use{not_applicable; none} → LA | know,heal: subject LA, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_v/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_v/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
