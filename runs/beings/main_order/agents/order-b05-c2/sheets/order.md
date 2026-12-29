# Sheet: which of two events comes first

For each being listed with your works, two events of its story are given, `A` and `B`, in one line each. Say in which order they happen **in the story** (not in which order the work tells them).

| Field | Values |
|---|---|
| `order` | `A_first` (A happens before B, or has begun before B) · `B_first` · `together` (the same event, two sides of one scene, or the one is part of the other) · `not_shown` (the files do not let you say) |

- Judge only from the files. If a line does not match anything in them, answer `not_shown` and say so in `doubts`.
- Two events of different storylines or episodes: by the order of the episodes, unless the files say otherwise.
- `not_shown` is a good answer: do not guess an order from what is usual.

Output: one `<imdb_id>.order.json` per work:
```json
{"imdb_id": "tt0000000", "beings": [{"id": "XX", "order": "A_first", "evidence": {"order": "..."}}], "doubts": []}
```
`evidence`: the facts of the files that show the order, in one line; `{}` when `not_shown`. `doubts`: a list of texts. No null.
