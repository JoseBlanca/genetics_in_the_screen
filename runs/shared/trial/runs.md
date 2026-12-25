# What each run is (not for coders)

The run folders have neutral names, since the coders see them in their paths.

| Run | Works | First stage | Coded |
|---|---|---|---|
| `runs/shared/run_a` | the 36 new trial works: 18 medical, 12 assisted reproduction, 6 on the mind (`works.json`, `medical`, `reproduction`, `mind`) | enrichment, which also writes the dossiers | in full, every work by two facts coders and two taggers |
| `runs/shared/run_b` | the 20 genetics works coded again (`genetics_random`, `genetics_chosen`), with copies of their dossiers | enrichment, which completes the old files | in full, one facts coder and one tagger |
| `runs/shared/run_c` | the 199 assisted reproduction works of `runs/medical/reproduction/selected.json` | enrichment | evidence only for now |

Made by `make_works.py` from `works.json` and `selected.json`; the lists as given to each run are `run_*.works.json`.
A reproduction series is coded only for its stories on that field: the agent finds the episodes, starting from the
known ones.
