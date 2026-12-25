You are storyline splitter split-b03-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another splitter splits the same series independently. For the series below you decide how it divides into storylines, the units every later coder will use. Follow the rules exactly, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are your rules;
2. for the series, the files listed with it: its enrichment file, starting with its table of stories (every arc and stand-alone episode with a story on a field, and its episode dossiers) and the paragraphs on each story; its dossier; and the episode dossiers in `runs/shared/run_b/dossiers/episodes/<episode id>.md` the table names, when the table and the paragraphs do not settle where a story begins and ends.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your series (1), with the fields that drive each:**
- tt0285331 — 24 — dossier `runs/shared/run_b/dossiers/tt0285331.md`; enrichment `runs/shared/run_b/dossiers/tt0285331.enrichment.md`
    - fields: genetic (relevant), reproductive (mention), medical (relevant), psychiatric (relevant), psychological (mention), mind_not_stated (relevant)
    - fields of its storylines: Ferragamo, Keith Palmer's psychiatrist (tt0502171, tt0502173, tt0502183, tt0502161, tt0502163, tt0502168, tt0502174, tt0502176): psychiatric (relevant); Janet York's operation (tt0502173, tt0502175): medical (relevant); Teri Bauer's examination and loss of memory (tt0502168, tt0502170, tt0502174, tt0502176, tt0502178): medical (relevant); George Mason's fatal radiation (tt0502185, tt0502187, tt0502190, tt0502186): medical (relevant); Paula Schaeffer woken instead of operated on (tt0502187, tt0502190): medical (central); Megan Matheson in hospital (tt0502187, tt0502190, tt0502192): medical (relevant); Dr. Spire forced to treat and to revive (tt0502191, tt0502193, tt0502195): medical (relevant); The Cordilla virus and the outbreak (tt0502216, tt0502218, tt0502220, tt0502222, tt0502224, tt0502226, tt0502228, tt0502230, tt0502232, tt0502210, tt0502212, tt0502213, tt0502215, tt0502217, tt0502219, tt0502221, tt0502223, tt0502225, tt0502227, tt0502229, tt0502231, tt0502209, tt0502211, tt0502214): genetic (central), medical (relevant); Tony Almeida's neck wound (tt0502222, tt0502226, tt0502228, tt0502230): medical (relevant); Alan Milliken's medicine withheld (tt0502215, tt0502217, tt0502219, tt0502221, tt0502231, tt0502209, tt0502211): medical (relevant); Nina Myers operated on (tt0502217): medical (relevant); Maya Driscoll in the CTU's clinic (tt0502233, tt0502235, tt0502240, tt0502248, tt0502250): medical (relevant), mind_not_stated (central); Paul Raines and Lee Jong (tt0502254, tt0502234, tt0502241, tt0502243): medical (central); Jack's feigned death (tt0502249): medical (relevant); Martha Logan's medicines and commitment (tt0502266, tt0502258, tt0502259, tt0502264, tt0807484, tt0933917): psychiatric (central); Tony Almeida in the clinic and his revival (tt0502266, tt0502258, tt0502264, tt0502265, tt0502267, tt1334623): medical (relevant); President Wayne Palmer's coma (tt0933916, tt0933918, tt0933919, tt0933920, tt0933902, tt0933904): medical (central); Audrey Raines's catatonia (tt0933907): psychiatric (central); Henry Taylor's operation (tt1091257, tt1091258, tt1091241): medical (relevant); Dubaku treated for his information (tt1091258, tt1091236): medical (relevant); The prion variant (tt1091239, tt1091241, tt1091242, tt1091243, tt1091244, tt1091245, tt1091247, tt1091248, tt1091249, tt1091250, tt1091251): genetic (central); Jack's illness and the donor treatment (tt1091241, tt1091242, tt1091243, tt1091244, tt1091245, tt1091247, tt1091248, tt1091249, tt1091250, tt1091251): genetic (relevant), medical (central); Oleg Bazhaev's radiation poisoning (tt1455275, tt1456663): medical (central); Ethan Kanin's heart attack (tt1463815, tt1463816, tt1463818): medical (relevant)

**How to split:**
- First decide the basis (sheet §2): `whole` (the series' story on its fields is one continuing story), `units` (more than one story on a field), `anthology` (a procedural or anthology with no continuing story on a field and no stand-alone episode whose plot an act of a field, or a claim about it, drives) or `thin` (very many episodes and too little to tell them apart).
- With `units`: each storyline is an arc (a story that continues across episodes, for as long as its central conflict continues: the same beings, project or threat, the same struggle unsettled; a new conflict is a new storyline even with the same characters; a season break, a new villain, or a change of sides or of aim does not start one while the same threat or project is unsettled) or a stand-alone episode whose plot an act of a field, or a claim about it, drives (without it the episode would tell another story). A scene or a line is not enough. Similar stand-alone episodes are never grouped. An episode that carries scenes of two storylines is listed in both; its actions are then coded each in the storyline it moves (curator, 2026-12-22). An episode whose plot on the field is a move in an arc's struggle belongs to the arc, not to a stand-alone storyline.
- A story in the table that is only the background (setting only), or only a mention, is left out: list it under `left_out` with the reason.
- Name each episode by the IMDb id of its episode dossier (`runs/shared/run_b/dossiers/episodes/<id>.md`). An arc lists every episode of it that has a dossier, in story order.

**Write**, in `runs/shared/run_b/split/split-b03-c2/` only, one `<imdb_id>.storylines.json` per series:

```
{
  "imdb_id": "tt…",
  "agent": "split-b03-c2",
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

Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_b --stage split --agent split-b03-c2` and fix every error it reports (do not open its source: the rules and this format are yours), until it reports none. Also write `feedback.md`: where the rules did not decide, with the episodes; minutes per series.

Helper files only in `runs/shared/run_b/split/split-b03-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the basis, the number of storylines, the stories left out, and the hardest call.
