You are fact coder heroes-facts-A in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). You code one part of a long series, following your sheet exactly. The series has been split by storyline so that every episode dossier is read: two other coders code the other storylines at the same time, and a joiner then merges the three parts into one fact coding. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**The work:** tt0813715 — *Heroes* (2006–2010), a series coded in units (arcs).

**Your storylines (units), with these exact labels:** "Chandra's list"

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. the series dossier `works/dossiers/tt0813715.md` and its enrichment file `works/dossiers/tt0813715.enrichment.md` (how the scientists are presented, what characters say about genetics, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). The enrichment's table "The genetic stories" lists the arcs; read the whole enrichment, but code only your storylines;
5. **every one** of these episode dossiers, in `works/dossiers/episodes/` (`<id>.md`, and `<id>.enrichment.md` where it exists): S1E1 `tt0759572`, S1E2 `tt0849980`, S1E3 `tt0840551`, S1E4 `tt0853635`, S1E5 `tt0853636`, S1E6 `tt0861136`, S1E7 `tt0860036`, S1E8 `tt0879074`, S1E9 `tt0875355`, S1E10 `tt0879577`, S1E11 `tt0902012`, S1E12 `tt0893453`, S1E13 `tt0901193`, S1E14 `tt0917146`, S1E15 `tt0928267`, S1E16 `tt0942525`, S1E17 `tt0950189`, S1E18 `tt0966897`, S1E19 `tt0969430`, S1E20 `tt0988309`, S1E22 `tt0988308`, S1E23 `tt0988307`. Read each one in full: the point of this split is that your coding rests on every episode of your storylines, not on a sample.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not other sheets or notes in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Shared ids.** So that the three parts can be merged, use these participant ids whenever the participant is the same one (keep the id even if you name it a little differently; use only those your storylines need): `CS` Chandra Suresh; `MS` Mohinder Suresh; `SH` Shanti Suresh; `SY` Sylar (Gabriel Gray); `NB` Noah Bennet; `CO` the Company (Primatech); `CB` Claire Bennet; `MG` Meredith Gordon; `PP` Peter Petrelli; `NP` Nathan Petrelli; `AP` Angela Petrelli; `AR` Arthur Petrelli; `PH` Pinehearst; `MO` Molly Walker; `VS` the Shanti virus; `VP` Victoria Pratt; `AM` Adam Monroe (Takezo Kensei); `KN` Kaito Nakamura; `BB` Bob Bishop; `NS` Niki Sanders; `MA` Maya Herrera; `TS` Tracy Strauss; `ZI` Dr. Zimmerman; `DM` Daphne Millbrook; `HI` Hiro Nakamura; `AN` Ando Masahashi; `FL` Flint Gordon; `US` the United States government; `AL` Alice (Angela's sister); `PA` people with abilities; `HU` humanity, the general public; `SA` Samson Gray; `DA` Emile Danko; `MP` Matt Parkman; `SU` Samuel Sullivan; `CR` the specials of Samuel's carnival; `KX` people with abilities exist. Give every other participant an id of short capitals starting with `X` (e.g. `XK`, `X2`), so it cannot collide with another part's. Number your actions from 1 upwards, in story-world order within your storylines (the joiner renumbers them).

**Procedure:**
1. Read the series dossier and enrichment, then your episode dossiers. Before coding anything, write `tt0813715.facts.json` in your folder with `imdb_id`, `title` ("Heroes"), `coder` ("heroes-facts-A"), `central_conflict` (one sentence for the whole series, sheet §2) and `units` listing only your storylines, each with `kind` `arc` and its own `central_conflict`. Never change these sentences afterwards.
2. Code your storylines in full, following the sheet's order of work (§1): every action's `unit` is one of your labels; every participant's `units` lists only your labels; `narrative_role` per unit for your units; `context` for the series as your storylines show it; `coding_basis` as your storylines' evidence allows. Aim at the sheet's per-unit target (S8) for each storyline, more where the episodes carry more genetic action, and say so in a doubt when over.
3. Run `uv run code/validate_coding.py facts runs/codification/trial100/heroes_split/facts/heroes-facts-A --fill`. Fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/codification/trial100/heroes_split/facts/heroes-facts-A/` only:
- `tt0813715.facts.json`;
- `episodes_read.md`: one line per episode dossier you read, with what it adds to the genetic thread ("setting only" when nothing);
- `feedback.md`: (a) rules that were unclear, with the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (e) minutes.

Helper files only in `runs/codification/trial100/heroes_split/facts/heroes-facts-A/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: actions per unit, the validator's final result, how many episode dossiers you read, and the three hardest calls.
