# Brief for the reviewers of the psychiatry split

**Scope:** in `runs/psychiatry_split/`: `private/results.py`, `private/compare.py`, `private/test_split.py`, `check.py`, `agree.py`, `build.py`. These are scripts under `runs/`, which the `coding` skill does not hold to the lint rules; report style only where it hides a mistake.

**The decision** (`private/plan.md`, the curator, 2026-12-29): the 93 works behind the psychiatry bar are each judged for four kinds of psychiatric act (`sheet.md`): care, imposed care, experiment, other ends. Two blind coders; a third reader decides where a value differs; where the values agree, the first coder's answer is used, sorting of acts included. One work, one vote within each kind. Within works, positive is above mixed and neutral, which share a level, and negative is below: the ranking used in all earlier comparisons of the project. Percentages have Wilson 95% intervals.

**What you cannot know from the code**
- Only `main/` counts; `pilot/` was coded with an earlier sheet.
- A difference in the sorting of acts alone does not call a third reader, by design.
- `GUARDING` in `compare.py` is one reading by the session, made after the portrayals were known, and is reported as such.
- `runs/portrayals/` belongs to another session: read it, change nothing.
- The curator asked for intervals and comparisons in this project's reports; they are not extras.
- No test needs to read the real tables.

**Numbers that will be reported:** `private/results/output.txt` and `private/results/compare.txt`. Tests: 10 pass (`uv run pytest runs/psychiatry_split/private/test_split.py -p no:cacheprovider`).

Launch no coder, change no file in scope, never commit, stay offline. Do not name to the curator any work listed in `runs/portrayals/private/human_key.json`.
