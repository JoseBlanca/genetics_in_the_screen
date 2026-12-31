You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0117218 — The Nutty Professor — dossier `works/dossiers/tt0117218.md`; enrichment `works/dossiers/tt0117218.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b04-c1/tt0117218.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b02-c1/tt0117218.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 6 SK modify{engineering; appearance,disease} → SK | heal,bond: subject SK, consent agreed, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 SK+JA modify{engineering; appearance,disease} → SH | know,heal: subject SH, consent no_one)
- tt0118583 — Alien: Resurrection — dossier `works/dossiers/tt0118583.md`; enrichment `works/dossiers/tt0118583.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b05-c1/tt0118583.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0118583.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 2 WR+GE+WI+USM create{cloning; whole_genome,ability} → R8,QU,OR | replicate,acquire,weapon,know (super-soldier))
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether her alien origin decides whose side Ripley 8 takes')
- tt0119891 — Phantoms — dossier `works/dossiers/tt0119891.md`; enrichment `works/dossiers/tt0119891.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b05-c1/tt0119891.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0119891.tags.json`
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0121765 — Star Wars: Episode II - Attack of the Clones — dossier `works/dossiers/tt0121765.md`; enrichment `works/dossiers/tt0121765.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b07-c1/tt0121765.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b04-c1/tt0121765.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt0126237 — Per Aspera Ad Astra — dossier `works/dossiers/tt0126237.md`; enrichment `works/dossiers/tt0126237.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b02-c1/tt0126237.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0126237.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe BL (the biomass, Glan's last experiment): action 20 BL damage{not_applicable; none} → TU,LP | not_applicable; action 19 RA free{not_applicable; none} → BL,TU,LP | weapon,protect)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access imposed)
- tt0130423 — The Third Twin — dossier `works/dossiers/tt0130423.md`; enrichment `works/dossiers/tt0130423.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b05-c1/tt0130423.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0130423.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0131613 — Teenage Mutant Ninja Turtles — dossier `works/dossiers/tt0131613.md`; enrichment `works/dossiers/tt0131613.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b18-c1/tt0131613.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b10-c1/tt0131613.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 68 PO create{engineering,evolution; appearance,ability} → FI | shape_heredity,mastery; action 69 PO argue{not_applicable; none} → FI,IE | shape_heredity; action 72 PO modify{engineering,evolution; appearance,ability} → AP | shape_heredity,reproduce; action 74 PO damage{not_applicable; none} → NY | shape_heredity; action 153 SL modify{unexplained; appearance} → NY | shape_heredity,control)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Gecko is not bad by nature: his upbringing made him a thief'; AC-H1 'being a mutant does not make one evil'; AC-H1 'it is Carter, not his mutation, that decides what he is')
    - `predictive_testing`: tagger no, rule yes (basis: action 47 DO discover{molecular_test; appearance} → KG | know; action 229 DR+HT discover{molecular_test; ability} → DO,RA,KQ | acquire,know)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 22 PE reject{none; appearance} → SP | not_stated (by_heredity); action 73 FI+PO confine{none; whole_genome} → TU | know (by_heredity); action 173 DS confine{none; whole_genome} → FR,LE,MI,MG | contain (by_heredity); action 195 GV rule{none; whole_genome} → MA,GP | protect,contain (by_heredity); action 226 MD confine{none; ability,appearance} → TU | acquire (by_heredity); context social_axis minority_allegory)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe IC (the ice creature (Frosty)): action 138 BR+IC damage{not_applicable; none} → AP,IR,VE,NY | spectacle)
- tt0142234 — Dragon Ball Z: Bio-Broly — dossier `works/dossiers/tt0142234.md`; enrichment `works/dossiers/tt0142234.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b04-c1/tt0142234.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b02-c1/tt0142234.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 3 CO+NI+SC create{engineering; ability} → BW | weapon (super-soldier))
- tt0178223 — After the Truth — dossier `works/dossiers/tt0178223.md`; enrichment `works/dossiers/tt0178223.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b06-c1/tt0178223.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0178223.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 9 AU discover{molecular_test,inference; identity} → KI,ME | identify)
- tt0189973 — Lupin the 3rd: Crisis in Tokyo — dossier `works/dossiers/tt0189973.md`; enrichment `works/dossiers/tt0189973.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b06-c1/tt0189973.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b03-c1/tt0189973.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 IS modify{engineering; disease,ability} → MA | heal)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe BW (Suzuki's biological weapons): action 5 RS create{engineering; disease} → BW | weapon)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
