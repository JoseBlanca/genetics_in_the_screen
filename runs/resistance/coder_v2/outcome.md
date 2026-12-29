# Second sheet: what comes of the act

Answer it when all the cases have their first sheet, and do not change the first sheet afterwards. For each case that you answered `resists: yes` or `attempted`, say what in fact comes of the act, whatever was meant by it. Facts only:
nobody asks whether it was right. Only what the files tie to the act counts: not everything that happens after it.

| Field | Values |
|---|---|
| `aim_reached` | `yes` · `partly` · `no` · `not_shown` |
| `better_off` | list, who is better off for it in the end: `made_being` (not themselves) · `other_people` · `self` · `power_holder` · `nobody` · `not_shown` |
| `worse_off` | list, who is hurt or worse off for it: `made_being` · `other_people` (those who had done nothing) · `self` · `power_holder` (and their people) · `nobody` · `not_shown` |
| `harm_foreseen` | if somebody innocent is worse off, did they foresee it? `yes` · `no` · `not_shown` · `not_applicable` |

One `<case>.outcome.json` per case:
```json
{"case": "c01", "aim_reached": "yes", "better_off": ["made_being"], "worse_off": ["self"], "harm_foreseen": "not_applicable", "evidence": {"aim_reached": "...", "better_off": "...", "worse_off": "..."}, "doubts": []}
```
`evidence`: one short fact or quotation for `aim_reached`, `better_off` and `worse_off`, unless `nobody` or `not_shown`. No file for a case that does not resist. No null.
