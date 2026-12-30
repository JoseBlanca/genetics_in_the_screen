You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_u/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0057942 — Chi lavora è perduto (In capo al mondo) — dossier `runs/shared/run_u/dossiers/tt0057942.md`; enrichment `runs/shared/run_u/dossiers/tt0057942.enrichment.md`; facts `runs/shared/run_u/facts/facts-b01-c1/tt0057942.facts.json`; tagger `runs/shared/run_u/tags/tags-b01-c1/tt0057942.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (psychiatric))
- tt0094794 — The Brain — dossier `runs/shared/run_u/dossiers/tt0094794.md`; enrichment `runs/shared/run_u/dossiers/tt0094794.enrichment.md`; facts `runs/shared/run_u/facts/facts-b02-c1/tt0094794.facts.json`; tagger `runs/shared/run_u/tags/tags-b01-c1/tt0094794.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0109086 — Almost Dead — dossier `runs/shared/run_u/dossiers/tt0109086.md`; enrichment `runs/shared/run_u/dossiers/tt0109086.enrichment.md`; facts `runs/shared/run_u/facts/facts-b03-c1/tt0109086.facts.json`; tagger `runs/shared/run_u/tags/tags-b02-c1/tt0109086.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 KA use{none; behaviour,disease} → TP,T1,T2 | know)
    - `human_experimentation`: tagger no, rule yes (basis: action 1 KA use{none; behaviour,disease} → TP,T1,T2 | know: subject TP, consent not_stated; action 1 KA use{none; behaviour,disease} → TP,T1,T2 | know: subject T1, consent not_stated; action 1 KA use{none; behaviour,disease} → TP,T1,T2 | know: subject T2, consent not_stated)
- tt0116192 — The Empty Mirror — dossier `runs/shared/run_u/dossiers/tt0116192.md`; enrichment `runs/shared/run_u/dossiers/tt0116192.enrichment.md`; facts `runs/shared/run_u/facts/facts-b03-c1/tt0116192.facts.json`; tagger `runs/shared/run_u/tags/tags-b02-c1/tt0116192.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
- tt0118041 — Unforgivable — dossier `runs/shared/run_u/dossiers/tt0118041.md`; enrichment `runs/shared/run_u/dossiers/tt0118041.enrichment.md`; facts `runs/shared/run_u/facts/facts-b03-c1/tt0118041.facts.json`; tagger `runs/shared/run_u/tags/tags-b02-c1/tt0118041.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'violence learned from the father against the will to change')
- tt0119217 — Good Will Hunting — dossier `runs/shared/run_u/dossiers/tt0119217.md`; enrichment `runs/shared/run_u/dossiers/tt0119217.enrichment.md`; facts `runs/shared/run_u/facts/facts-b04-c1/tt0119217.facts.json`; tagger `runs/shared/run_u/tags/tags-b02-c1/tt0119217.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether the abuse that made Will push people away decides who he is')
- tt0163799 — Psy-Warriors — dossier `runs/shared/run_u/dossiers/tt0163799.md`; enrichment `runs/shared/run_u/dossiers/tt0163799.enrichment.md`; facts `runs/shared/run_u/facts/facts-b04-c1/tt0163799.facts.json`; tagger `runs/shared/run_u/tags/tags-b02-c1/tt0163799.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_enhancement`: tagger no, rule yes (basis: action 2 UN+WA+SV+NO+HO use{not_applicable; none} → ST,TU,RI | know,enhance; action 11 UN+WA use{not_applicable; none} → ST | enhance,weapon)
- tt0212275 — A Killer in Every Corner — dossier `runs/shared/run_u/dossiers/tt0212275.md`; enrichment `runs/shared/run_u/dossiers/tt0212275.enrichment.md`; facts `runs/shared/run_u/facts/facts-b05-c1/tt0212275.facts.json`; tagger `runs/shared/run_u/tags/tags-b03-c1/tt0212275.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can conditioning remake a killer')
- tt0219822 — Human Nature — dossier `runs/shared/run_u/dossiers/tt0219822.md`; enrichment `runs/shared/run_u/dossiers/tt0219822.enrichment.md`; facts `runs/shared/run_u/facts/facts-b05-c1/tt0219822.facts.json`; tagger `runs/shared/run_u/tags/tags-b03-c1/tt0219822.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: participant ED genetic_status disease_variant)
- tt0233910 — Isola: Multiple Personality Girl — dossier `runs/shared/run_u/dossiers/tt0233910.md`; enrichment `runs/shared/run_u/dossiers/tt0233910.enrichment.md`; facts `runs/shared/run_u/facts/facts-b05-c1/tt0233910.facts.json`; tagger `runs/shared/run_u/tags/tags-b03-c1/tt0233910.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 MB+YT use{not_applicable; none} → YT | know: subject YT, consent agreed, harmed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_u/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_u/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
