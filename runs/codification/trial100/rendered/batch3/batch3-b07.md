You are reviser batch3-b07 in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding: facts, conflict entries, judgements and tags. Since then one rule has changed (below), and some works carry a note from the curator. Bring each coding into line with them: change what they require and nothing else; do not re-judge the work.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/judgements.md` (in full first), `docs/agent_docs/sheets/B/judgements_format.md`, `docs/agent_docs/sheets/B/judgements_appendix_directions.md`; `docs/agent_docs/sheets/facts.md` §2 (the rows "biological agent or drug" and `technique`) and `docs/agent_docs/sheets/facts_format.md`; `docs/agent_docs/sheets/B/tags.md` and `runs/codification/trials/tags/coder_format.md`;
2. for each work, the files listed with it; for a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a change turns on an episode.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (6):**
- tt1920846 — Another World — dossier `works/dossiers/tt1920846.md`; enrichment `works/dossiers/tt1920846.enrichment.md`; facts `runs/codification/trial100/facts/fact-p1-b03-c1/tt1920846.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p1-b03-chosen-adj/tt1920846.conflicts.json`; judgements `runs/codification/trial100/batch2/batch2-b14/tt1920846.judgements.json`; tags `runs/codification/trial100/derived_b2/tags_settled/tt1920846.tags.json`
  Actions coded with a medical technique only (`biologic`): 1.
- tt1185876 — Chuck "Chuck Versus the Ex" — dossier `works/dossiers/tt1185876.md`; enrichment `works/dossiers/tt1185876.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b08-c1/tt1185876.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p2-b08-chosen-rev/tt1185876.conflicts.json`; judgements `runs/codification/trial100/batch2/batch2-b13/tt1185876.judgements.json`; tags `runs/codification/trial100/derived_b2/tags_settled/tt1185876.tags.json`
  Actions coded with a medical technique only (`biologic`): 2, 9, 10, 11.
- tt0110093 — I Love Trouble — dossier `works/dossiers/tt0110093.md`; enrichment `works/dossiers/tt0110093.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b05-c1/tt0110093.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p2-b05-chosen-rev/tt0110093.conflicts.json`; judgements `runs/codification/trial100/batch2/batch2-b13/tt0110093.judgements.json`; tags `runs/codification/trial100/derived_b2/tags_settled/tt0110093.tags.json`
  Actions coded with a medical technique only (`biologic`): 2.
- tt0119860 — Parasite Eve — dossier `works/dossiers/tt0119860.md`; enrichment `works/dossiers/tt0119860.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b06-c1/tt0119860.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p2-b06-chosen-rev/tt0119860.conflicts.json`; judgements `runs/codification/trial100/batch2/batch2-b13/tt0119860.judgements.json`; tags `runs/codification/trial100/derived_b2/tags_settled/tt0119860.tags.json`
  Actions coded with a medical technique only (`biologic`): 7.
- tt10367074 — Save Sandra — dossier `works/dossiers/tt10367074.md`; enrichment `works/dossiers/tt10367074.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b12-c1/tt10367074.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p2-b12-chosen-rev/tt10367074.conflicts.json`; judgements `runs/codification/trial100/batch2/batch2-b12/tt10367074.judgements.json`; tags `runs/codification/trial100/derived_b2/tags_settled/tt10367074.tags.json`
  Actions coded with a medical technique only (`biologic`): 8.
- tt0076458 — The Night They Took Miss Beautiful — dossier `works/dossiers/tt0076458.md`; enrichment `works/dossiers/tt0076458.enrichment.md`; facts `runs/codification/trial100/facts/fact-p1-b01-c1/tt0076458.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p1-b01-chosen-adj/tt0076458.conflicts.json`; judgements `runs/codification/trial100/batch2/batch2-b14/tt0076458.judgements.json`; tags `runs/codification/trial100/derived_b2/tags_settled/tt0076458.tags.json`
  Actions coded with a medical technique only (`biologic`): 1, 2.

**The rule (rule 8): ordinary medicine is not genetics** (facts §2 "biological agent or drug"; judgements §9). A medical treatment (vaccine, serum, antibodies, transfusion, stem cells, a cure) counts as a genetic act only when the story makes it genetic: it was made by genetic engineering, it changes or repairs genes, or the story presents it as genetic; or it is current genetics that is part of ordinary medicine (a genetic test or diagnosis, embryo screening) and the work shows it as such. Otherwise it is ordinary medicine. Harming people with a made pathogen stays genetic; so does making the pathogen.

For each listed action coded `biologic` only, decide from the dossier whether the story makes it genetic. If not:
- write a revised copy of the fact file with that action's `technique` set to `["not_applicable"]`, nothing else changed (one revised file per work, covering all such actions);
- in the judgements: whoever only gives, makes or seeks such ordinary medicine is not a practitioner by it (drop the practitioner direction where it rests only on such acts; set their `scientists` record per §10: a scientist or clinician who is no longer a practitioner keeps a record with `weighs_people_first: not_applicable`, anyone else loses it); a direction on such an act becomes `0` with a reason; a judgement on the act itself is dropped unless it stays in the minimum set or a conflict entry carries it;
- if the work's main genetic act was ordinary medicine, judge the work's or unit's real main genetic act (as `unmarked` if the work takes no stance on it);
- check `portrayal` and `intervention_outcome`: change them when the evidence now requires it (for instance a positive side that rested only on ordinary medicine), with a reason;
- check the tags `gene_therapy`, `human_experimentation` and `human_enhancement` against the dossier in the light of the rule, and correct them in a copy of the tags file if they rested on ordinary medicine.

Also apply any curator note given with a work.

**Write**, in `runs/codification/trial100/batch3/batch3-b07/` only:
- one `<imdb_id>.judgements.json` per work: the input judgements with your changes (format of `judgements_format.md`; valid JSON, no null, every reference exists in the fact coding or conflicts file; `analyst`: your agent name). Keep the `adjudication` and `revision` lists and append to `revision` one record per change: `{"rule": 8|9, "item": "judgement"|"direction"|"fate"|"change"|"scientist"|"portrayal"|"intervention_outcome"|"doubt"|"fact"|"tag", "ref": "…", "unit": "<unit or not_applicable>", "change": "added"|"dropped"|"field", "field": "<field or \"\">", "before": "…", "after": "…", "reason": "<one sentence citing the evidence>"}` (rule 9: a curator note).
- `<imdb_id>.facts.json` only when you change the fact coding; `<imdb_id>.tags.json` only when you change a tag (a full copy; append to its `settled` list a record `{"tag", "value", "rule": "decision 31", "hand": "<previous value>", "reason"}`).
- Check that each file parses and every reference exists (a short script in `runs/codification/trial100/batch3/batch3-b07/scratch/`).
- `feedback.md`: per work, which medical acts you judged genetic and which ordinary, and why; changes to portrayal or outcome; any case where the rule was hard to apply (under 400 words).

Helper files only in `runs/codification/trial100/batch3/batch3-b07/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: per work, the acts made ordinary and the portrayal or outcome changes; the files you wrote.
