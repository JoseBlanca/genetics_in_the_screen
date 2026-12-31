# Changes and events after the freeze

`protocol.md` is itself frozen, so its changes are kept here.

- **2026-12-31, 15:32.** Queries, rules and ID map frozen, before any title outside Phase A's sample was searched.
- **15:35.** R010's addendum read. It was published at 15:25, before this freeze, but was not opened until after it. No query changed.
  It gets its own map (`id_map_addendum.csv`) and its own table of dates. The one new unit, kidney matching, uses existing queries.
- **15:45.** The selection was frozen with its checksum, and the passages drawn.
- **The blind sample has 82 passages, not 100.** Rare applications have few titles left that this session had not read. The rule was
  not changed and the sample was not topped up.
- **A setting for hepatitis, newborn and outbreak was added** to R012's seven. R012 decides whether to use them.
- **Blind validation, after approval.** The analysis plan and `blind.py` were fixed with checksums before any reader started. Eight readers and a third
  for 6 passages; about 400,000 tokens. Sample, queries and sheet unchanged.
- **R010's clarification 02** was read after the readers had been launched. It does not change this validation, and `science_named` is not converted into terminology.
- **Later reports** (`distance_proposal.md`, `within_work_feasibility.md`, `r012_fallback.md`) use existing codings only. `feasibility.py` was added for their counts.
- **Curator's decisions, same day.** Fallback adopted with four additions; livestock drawn apart from the frozen selection (`../handoff_r012/`), because the
  candidates hold only 7 eligible series; no substitution after the draw. Categories of relation to the genetic step adopted. Comparison within the 48 works closed.
- **The count of "closest" categories was removed** from `tables/distance.csv`: they are not a scale.
- **Code review, same day.** Four independent reviewers: method, counting, tests, conventions. No title was lost or counted twice. Corrected, each with a test where it is code:
  - An episode of R002 or of the reserved works now keeps its **whole series** out of R012's counts. Open series: insulin 247 to 246, police DNA 1,033 to 1,030; two comparison counts fell by one. The livestock draw
    is the same.
  - "Any year" now includes titles without a year and is counted before the exclusions, in both tables.
  - R012's weights stand for 94,943 titles, not 188,550. `series_probability.csv` was added, because R012 draws series and the key gives titles.
  - Works with a clear harm and a clear benefit under one technique: 19 of the 192 and 12 of the 48, not 16 and 11. "None recorded" was split in three.
  - Intervals of true cases are now computed from unrounded limits (`tables/true_cases.csv`).
  - `after.py` refuses to rewrite the frozen selection.
- **Known and left as they are, because the files are frozen:**
  - `search.py`, `../retrieval.py` and `blind.py`: a default value, some error messages and the choice of weights (`blind_results.md`). No count is affected, except the weighted figure, where both choices are given.
  - `blind/key.csv`: two columns of group sizes count different things (series and titles). No result uses them.
- **Data gaps found:** one archive file could not be parsed (`OpenSubtitles/raw/en/1486187/1956669802.xml`). For 835 episodes the archive's path names another series than IMDb; one is a candidate (C07303).
- **Two changes to Phase A's folder:** a dated note at the top of its `README.md`, and `check.sh`, which now fails when a check fails and leaves `phase_b/` to its own script. Its results are untouched.
- **Left in Phase A's code:** the help text of `run.py` places `versions.csv` in the main folder; it is in `tables/`.
