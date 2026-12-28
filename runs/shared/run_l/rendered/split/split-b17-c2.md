You are storyline splitter split-b17-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another splitter splits the same series independently. For the series below you decide how it divides into storylines, the units every later coder will use. Follow the rules exactly, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are your rules;
2. for the series, the files listed with it: its enrichment file, starting with its table of stories (every arc and stand-alone episode with a story on a field, and its episode dossiers) and the paragraphs on each story; its dossier; and the episode dossiers in `runs/shared/run_l/dossiers/episodes/<episode id>.md` the table names, when the table and the paragraphs do not settle where a story begins and ends.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your series (1), with the fields that drive each:**
- tt6135682 — Marvel's Spider-Man — dossier `runs/shared/run_l/dossiers/tt6135682.md`; enrichment `runs/shared/run_l/dossiers/tt6135682.enrichment.md`
    - fields: genetic (central), medical (relevant), medical_research (relevant), nature_study (mention)
    - fields of its storylines: Jackal's spider army (tt7082912, tt7275002, tt7275008, tt7772376, tt7772378): genetic (central), medical (mention), medical_research (relevant); Rhino (tt7274994, tt7274992, tt7772376, tt8539594, tt12810280): genetic (central), medical (relevant), medical_research (relevant); Wolf crystal (Halloween Moon) (tt7287124): genetic (central), medical (relevant), medical_research (relevant); Lizard (tt7772374, tt12935760): genetic (central), medical (relevant), medical_research (relevant); Spider-Island (tt7866166, tt7866168, tt7866174, tt7866178, tt7866180): genetic (central), medical (relevant), medical_research (relevant); Hobgoblin (tt7866182, tt7866184): genetic (relevant), medical (relevant), medical_research (central); AIM's power transfer (School of Hard Knocks) (tt8592028): genetic (relevant), medical_research (central); Alchemax's subjects (Cloak and Dagger) (tt11000944): medical_research (relevant); Synthetic symbiote and Anti-Venom (tt12128334, tt12360828): genetic (mention), medical (relevant), medical_research (relevant); Dark Goblin (Generations) (tt12935760): genetic (central), medical (relevant), medical_research (relevant)

**How to split:**
- First decide the basis (sheet §2): `whole` (the series' story on its fields is one continuing story), `units` (more than one story on a field), `anthology` (a procedural or anthology with no continuing story on a field and no stand-alone episode whose plot an act of a field, or a claim about it, drives) or `thin` (very many episodes and too little to tell them apart).
- With `units`: each storyline is an arc (a story that continues across episodes, for as long as its central conflict continues: the same beings, project or threat, the same struggle unsettled; a new conflict is a new storyline even with the same characters; a season break, a new villain, or a change of sides or of aim does not start one while the same threat or project is unsettled) or a stand-alone episode whose plot an act of a field, or a claim about it, drives (without it the episode would tell another story). A scene or a line is not enough. Similar stand-alone episodes are never grouped. An episode that carries scenes of two storylines is listed in both; its actions are then coded each in the storyline it moves (curator, 2026-12-22). An episode whose plot on the field is a move in an arc's struggle belongs to the arc, not to a stand-alone storyline.
- A story in the table that is only the background (setting only), or only a mention, is left out: list it under `left_out` with the reason.
- Name each episode by the IMDb id of its episode dossier (`runs/shared/run_l/dossiers/episodes/<id>.md`). An arc lists every episode of it that has a dossier, in story order.

**Write**, in `runs/shared/run_l/split/split-b17-c2/` only, one `<imdb_id>.storylines.json` per series:

```
{
  "imdb_id": "tt…",
  "agent": "split-b17-c2",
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

Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_l --stage split --agent split-b17-c2` and fix every error it reports (do not open its source: the rules and this format are yours), until it reports none. Also write `feedback.md`: where the rules did not decide, with the episodes; minutes per series.

Helper files only in `runs/shared/run_l/split/split-b17-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the basis, the number of storylines, the stories left out, and the hardest call.
