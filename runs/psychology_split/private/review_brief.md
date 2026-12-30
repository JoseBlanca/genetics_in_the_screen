# Brief for the reviewers

- **In scope:** `runs/psychology_split/build.py`, `check.py`, `agree.py`, `private/results.py`, `private/test_split.py`. The run is over: `main/` holds the coders' answers and is not to be changed.
- **What it carries out:** `private/plan.md` (question, works, rules confirmed) and `sheet.md`. Results: `private/results/`, `output.txt`.
- **Copied from the psychiatry split** (`runs/psychiatry_split/`), whose scripts passed the same review on 29 December. New here: `group_of`, `read_works`, `draw_pilot` and the constants in `build.py`; `read_works`,
  `join_care` and `compare_fields` in `results.py`, and the last test.
- **Known:** *The Death of Richie* has psychological acts and no settled portrayal of psychology, so the row "as a whole" has 83 works. The four works psychology does not drive are left out on purpose, by id.
  "Mixed" and "neutral" are one level in the comparisons within a work. The file psychiatry `settled.csv` is another session's result and is only read. The style of `runs/` scripts is terse on purpose; ruff excludes the folder.
- **Joined care:** the worse and the better value of care and imposed care are given because the psychology sheet has rules on deceived and grudging patients that the psychiatry sheet lacks; they move acts between those two kinds.
- Write only in your scratch folder. Do not commit.
