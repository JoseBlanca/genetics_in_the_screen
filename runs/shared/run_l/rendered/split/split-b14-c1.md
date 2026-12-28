You are storyline splitter split-b14-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another splitter splits the same series independently. For the series below you decide how it divides into storylines, the units every later coder will use. Follow the rules exactly, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are your rules;
2. for the series, the files listed with it: its enrichment file, starting with its table of stories (every arc and stand-alone episode with a story on a field, and its episode dossiers) and the paragraphs on each story; its dossier; and the episode dossiers in `runs/shared/run_l/dossiers/episodes/<episode id>.md` the table names, when the table and the paragraphs do not settle where a story begins and ends.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your series (1), with the fields that drive each:**
- tt3148266 — 12 Monkeys — dossier `runs/shared/run_l/dossiers/tt3148266.md`; enrichment `runs/shared/run_l/dossiers/tt3148266.enrichment.md`
    - fields: genetic (central), reproductive (mention), medical (relevant), medical_research (relevant), psychiatric (relevant), psychological (relevant)
    - fields of its storylines: The virus (tt4135892, tt4135886, tt4135904, tt4135960, tt4136010, tt4146402, tt4188922, tt4189068, tt4520928, tt4700858, tt5248858, tt7067018, tt8400858): genetic (central); Olivia and the Messengers (tt4189068, tt5248862, tt6165682, tt7178250, tt8400858): genetic (central), reproductive (mention); The search for a cure (tt4131526, tt4129690, tt5248858): genetic (mention), medical_research (central); Jones's serum and test subjects (tt4135892, tt4135960, tt4146402, tt5210560, tt7013660): genetic (mention), medical_research (relevant); Cole's cure (tt4189062): genetic (relevant), medical (central); Fever in Haiti (tt4135904): genetic (mention), medical (central); Patients of the mission (tt4520928, tt4866402, tt5248854, tt5248880, tt6659954, tt7178256): medical (relevant); Athan and Eliza (tt6165756): medical (relevant); Jennifer and the asylums (tt4135886, tt4188922, tt4866400, tt4866402, tt4866406, tt5248858): psychiatric (central); What made the Witness (tt5964102, tt6165730, tt6165742, tt6165750): genetic (relevant), psychological (relevant)

**How to split:**
- First decide the basis (sheet §2): `whole` (the series' story on its fields is one continuing story), `units` (more than one story on a field), `anthology` (a procedural or anthology with no continuing story on a field and no stand-alone episode whose plot an act of a field, or a claim about it, drives) or `thin` (very many episodes and too little to tell them apart).
- With `units`: each storyline is an arc (a story that continues across episodes, for as long as its central conflict continues: the same beings, project or threat, the same struggle unsettled; a new conflict is a new storyline even with the same characters; a season break, a new villain, or a change of sides or of aim does not start one while the same threat or project is unsettled) or a stand-alone episode whose plot an act of a field, or a claim about it, drives (without it the episode would tell another story). A scene or a line is not enough. Similar stand-alone episodes are never grouped. An episode that carries scenes of two storylines is listed in both; its actions are then coded each in the storyline it moves (curator, 2026-12-22). An episode whose plot on the field is a move in an arc's struggle belongs to the arc, not to a stand-alone storyline.
- A story in the table that is only the background (setting only), or only a mention, is left out: list it under `left_out` with the reason.
- Name each episode by the IMDb id of its episode dossier (`runs/shared/run_l/dossiers/episodes/<id>.md`). An arc lists every episode of it that has a dossier, in story order.

**Write**, in `runs/shared/run_l/split/split-b14-c1/` only, one `<imdb_id>.storylines.json` per series:

```
{
  "imdb_id": "tt…",
  "agent": "split-b14-c1",
  "basis": "units",                      // units · whole · anthology · thin
  "storylines": [                        // [] unless the basis is units
    {"label": "Egghead", "kind": "arc", "episodes": ["tt…", "tt…"],
     "conflict": "one sentence: the central conflict of this storyline"},
    {"label": "Ep 5 \"Title\"", "kind": "episode", "episodes": ["tt…"], "conflict": "…"}
  ],
  "left_out": [{"story": "label in the table", "why": "setting only: …"}],
  "doubts": [{"question": "…", "chose": "…", "alternative": "…"}]
}
```

Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_l --stage split --agent split-b14-c1` and fix every error it reports (do not open its source: the rules and this format are yours), until it reports none. Also write `feedback.md`: where the rules did not decide, with the episodes; minutes per series.

Helper files only in `runs/shared/run_l/split/split-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the basis, the number of storylines, the stories left out, and the hardest call.
