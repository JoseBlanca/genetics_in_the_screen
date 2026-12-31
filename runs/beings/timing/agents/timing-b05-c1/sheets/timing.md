# Sheet: danger, harm and judgement in time

Each being listed with your works, at some time, escapes, disobeys, refuses what it was made or kept for, or turns against whoever controls it. "Breaking away" is that act. If it does so more than once, take the act that the story gives most weight, and describe it in `which`; everything else is told with respect to that act.

| Field | Values |
|---|---|
| `which` | the act, in one line; `none` if the files show no such act (then answer nothing else for this being) |
| `danger_before` | **before** the act, does the work present the being, or the chance that it gets away, as a danger to people who have done nothing to it? (somebody warns and the telling bears it out, it has already hurt somebody, it was built to kill) `yes` · `no` · `not_shown` |
| `danger_at` | **in** the act, are such people put in danger? `yes` · `no` · `not_shown` |
| `harm_innocents` | **after** the act, and because it is out of control, does it kill, wound, capture or ruin people who have done nothing to it? `yes` · `attempted` · `no` · `not_shown` |
| `harm_responsible` | does it kill, wound, capture or ruin those who made, held, used or commanded it? `yes` · `attempted` · `no` · `not_shown` |
| `harm_responsible_when` | `in_the_act` · `after` · `both` · `not_shown` · `not_applicable` (no such harm) |
| `view_at_the_time` | how the telling judges the act **as it happens**, by how it frames it then, whatever comes of it later |
| `view_by_the_end` | how the telling judges **that same act**, looking back from the end of the story |
| `view_changes_with` | the event with which that judgement changes, in one line; `none` when the two views are the same or one is `not_shown` |

Values of both views: `approved` · `condemned` · `divided` (some of both, or argued without being settled) · `no_side` (the work takes no side) · `not_shown` (the files do not tell how the work sees it at that time).

**Rules**
- Judge only from the files. Not from memory of the work, nor from what such stories are usually like.
- `no` when the files tell enough that it would be there if it happened; `not_shown` when they tell too little. Both are good answers.
- What a character thinks is not the work's view, unless the telling sides with that character or lets events bear them out.
- **A disaster is not a verdict.** That the act ends in deaths does not show that the work condemns it; a good result is not by itself approval. A later crime can be condemned while the act of breaking away is still seen as right: judge the act only.
- **The two views may well be the same.** Answer a change only when the files show one. A dossier that sums the story up without saying how the moment is told gives `not_shown` for that time: do not carry one view over to the other.
- A group is answered as a whole.

Output: one `<imdb_id>.timing.json` per work:
```json
{"imdb_id": "tt0000000", "beings": [{"id": "XX", "which": "it climbs out of the tank at night", "danger_before": "no", "danger_at": "no", "harm_innocents": "yes", "harm_responsible": "yes", "harm_responsible_when": "after",
 "view_at_the_time": "no_side", "view_by_the_end": "not_shown", "view_changes_with": "none", "evidence": {"harm_innocents": "...", "harm_responsible": "..."}}, {"id": "YY", "which": "none", "evidence": {}}], "doubts": []}
```
`evidence`: one short fact or quotation from the files for every field that is `yes` or `attempted`, and for each view that is `approved`, `condemned` or `divided`. `doubts`: a list of texts. No null.
