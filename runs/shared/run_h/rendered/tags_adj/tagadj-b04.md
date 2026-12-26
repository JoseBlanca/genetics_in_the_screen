You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_h/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (7), with the tags to decide:**
- tt2592614 — Resident Evil: The Final Chapter — dossier `runs/shared/run_h/dossiers/tt2592614.md`; enrichment `runs/shared/run_h/dossiers/tt2592614.enrichment.md`; facts `runs/shared/run_h/facts/facts-b15-c1/tt2592614.facts.json`; tagger `runs/shared/run_h/tags/tags-b08-c1/tt2592614.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt3164782 — From Dark — dossier `runs/shared/run_h/dossiers/tt3164782.md`; enrichment `runs/shared/run_h/dossiers/tt3164782.enrichment.md`; facts `runs/shared/run_h/facts/facts-b16-c1/tt3164782.facts.json`; tagger `runs/shared/run_h/tags/tags-b08-c1/tt3164782.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 5 KA use{not_applicable; none} → KA | know: subject KA, consent agreed, harmed)
- tt3644610 — The Truth About Beauty — dossier `runs/shared/run_h/dossiers/tt3644610.md`; enrichment `runs/shared/run_h/dossiers/tt3644610.enrichment.md`; facts `runs/shared/run_h/facts/facts-b16-c1/tt3644610.facts.json`; tagger `runs/shared/run_h/tags/tags-b08-c1/tt3644610.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 3 CP care{not_applicable; none} → GJ | enhance; action 5 KD care{not_applicable; none} → GJ | enhance; action 6 WS care{not_applicable; none} → WE | enhance; action 11 CP care{not_applicable; none} → GJ | enhance,spectacle; action 14 WS care{not_applicable; none} → WE | enhance; action 16 WD care{not_applicable; none} → WE | enhance; action 17 UC care{not_applicable; none} → WE | enhance)
- tt3949936 — The Secret Society of Souptown — dossier `runs/shared/run_h/dossiers/tt3949936.md`; enrichment `runs/shared/run_h/dossiers/tt3949936.enrichment.md`; facts `runs/shared/run_h/facts/facts-b17-c1/tt3949936.facts.json`; tagger `runs/shared/run_h/tags/tags-b09-c1/tt3949936.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 KR+VE+ST use{not_applicable; none} → GP | know,weapon: subject GP, consent not_stated, harmed)
- tt5481404 — Dead Rising: Endgame — dossier `runs/shared/run_h/dossiers/tt5481404.md`; enrichment `runs/shared/run_h/dossiers/tt5481404.enrichment.md`; facts `runs/shared/run_h/facts/facts-b17-c1/tt5481404.facts.json`; tagger `runs/shared/run_h/tags/tags-b09-c1/tt5481404.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (medical))
- tt5807050 — Lockdown — dossier `runs/shared/run_h/dossiers/tt5807050.md`; enrichment `runs/shared/run_h/dossiers/tt5807050.enrichment.md`; facts `runs/shared/run_h/facts/facts-b18-c1/tt5807050.facts.json`; tagger `runs/shared/run_h/tags/tags-b09-c1/tt5807050.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt6155546 — Callisto — dossier `runs/shared/run_h/dossiers/tt6155546.md`; enrichment `runs/shared/run_h/dossiers/tt6155546.enrichment.md`; facts `runs/shared/run_h/facts/facts-b18-c1/tt6155546.facts.json`; tagger `runs/shared/run_h/tags/tags-b09-c1/tt6155546.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `hereditary_disease`: tagger no, rule yes (basis: participant KYR genetic_status disease_variant)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 WIN use{not_applicable; none} → KYR,SUB | know,heal: subject KYR, consent not_stated; action 2 WIN use{not_applicable; none} → KYR,SUB | know,heal: subject SUB, consent not_stated)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_h/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_h/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
