# Review of the tension document: brief (2026-12-12)

## The project

*Genetics on Screen* is a database of fiction films and TV about genetics. A codification study is
building a method by which AI agents code each work. One part of the method is the **tensions**:
the value conflicts a work stages, for example the creature owed care against the creature owned,
or the sacred order against human power. Two tension analysts read each work's dossier, record the
tensions it stages, with their poles, their mode, their centrality and the work's answer, and an
adjudicator settles their disagreements.

## Why this review

The tension document grew by adding ideas, one run at a time. Its structure and the overlaps
between tensions have never been reviewed as a whole. The curator wants **distinct tensions**:
two analysts reading the same work should not be able to file one conflict under two numbers. A
hierarchy is welcome: kinds of tension and subkinds within them.

The symptoms so far:
- a growing **precedence list** for numbers that collide (`pilot/tension_sheet.md`);
- "second numbers" for the same good;
- in stage 3, disagreements over which number to use doubled (3 → 7 on 23 works), from gaps in
  that list.

The review should draw on the literary and narrative literature: theories of conflict and of
dramatic situations, thematic criticism, the criticism of science and genetics in fiction, and
moral philosophy where it bears on conflicts between goods. Use the literature to test and ground
the structure, not as decoration: say where a source supports a distinction, contradicts it or
suggests one we lack.

## Read first

All paths are relative to `agents/codification/`.

- `6_tensions.md`: the tension document, with its rationale and prior-work table. Its first
  section is the curator's definition of an elemental tension. That definition is the curator's
  ruling: you may argue for changing it, but say so plainly and separately.
- `pilot/tension_sheet.md`: the short sheet the analysts actually use.
- `pilot/tension_format.md`: the output format.
- `pilot/rulings.md`: the curator's rulings (the sections on tensions).
- The tension sections of `study/stage2/results.md` and `study/stage3/results.md`, and
  `study/stage2/run_problems.md` and `study/stage3/run_problems.md`.
- The adjudicator's and analysts' feedback: `study/stage3/J/feedback.md`,
  `study/stage3/T1/feedback.md`, `study/stage3/T2/feedback.md`, and the `study/stage2/J-b*/`,
  `T1-b*`, `T2-b*` feedback files.
- The adjudications themselves, `study/stage3/J/*.tensions.json` and `study/stage2/J-b*/`, where
  they show a collision.

Dossiers of individual works are in `data/dossiers/<imdb_id>.md` if you need an example.

## The deliverable: `proposal.md` in your folder

1. **Diagnosis:** the overlaps, the redundancies, the gaps and the structural problems, each with
   evidence from the document, the runs or the literature.
2. **A principle of distinctness:** what makes two tensions different. For example, different
   goods in conflict, a different relation between the bearers, or a different level. And a test
   an analyst can apply.
3. **The proposed structure:** kinds, tensions and subkinds. For each tension:
   - its poles;
   - one line telling it from its nearest neighbours;
   - two or three example works;
   - its answers.
4. **A mapping** from every current number to the new structure: kept, merged, split, moved or
   dropped, and why.
5. **What it does to the precedence list.** Ideally a structure that needs little or none.
6. **Grounding in the literature:** what you used, and how. Keep a short bibliography.
7. **Open questions for the curator.**

## Afterwards

You will receive the other reviewer's proposal, write a response to it, and then work with the
other reviewer toward one joint proposal. Keep your notes so that you can do this.

## Rules

- Write only in your own folder, `tension_review/<your name>/`. Never edit `6_tensions.md`,
  anything in `pilot/` or `study/`, or any other project file. Temporary files go only in your
  folder too.
- Never read `source_data/` (copyrighted material).
- Never commit.
- Search the web freely. Fetch pages only through `uv run scripts/webget.py <url>`, from the
  repository root `/Users/jose/analyses/film_and_genetics`; it caches them. Run any Python with
  `uv run`.
- Write plainly, in British English, for a curator who is a geneticist, not a literary scholar:
  explain a term the first time you use it.
