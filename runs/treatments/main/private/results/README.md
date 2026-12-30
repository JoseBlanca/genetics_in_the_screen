# Tables of the main round

Written by `analyse.py` (`after_*.csv` by `after.py`, `earlier.csv` by `earlier.py`) from the settled answers, the coders' files, `works.csv`, `field_acts.json` and `title_types.csv`. Seed 20261256, 10000 draws.

- Values, limits and differences are per cent or percentage points. `value` is a mean over works (one work, one vote); `positive` to `cannot_tell` count treatments. In "worst treatment" and "mean score" the value is another measure.
- `low` and `high`: 95%, whole works drawn again, as planned; too narrow in small groups near 0 or 100, so read them beside `low_newcombe` and `high_newcombe` (levels: Wilson). A draw without works in a small cell is left out.
- `works` leaves out those that nobody could judge, counted beside it.
- Side B looks for harm among the treatments of the field (in the two views that take in more treatments, among those), not among all those of the work. There the first two steps are the same by construction.
- Agreement is before settling. A treatment with acts never pairs with one listed without any, so "listed by both" is a little too low.
- The work of two fields appears under both.
- **`after_*.csv` were chosen after seeing the results.** In `after_payers.csv` the categories count the answer named in `judged`.
- `earlier.csv`: `before` is the mean share of acts called endorsed among those judged, `now` the mean share of treatments called positive. Some works in `only_now` met the conditions before too, but none of their acts had been judged.
