# Sheet: made and changed beings

For each being listed with your works (somebody or something made or changed by what people do with living matter), say what the work shows of it.
Judge from the evidence in the files, not from memory of the work or from what such beings are usually like. Answer for the being **after** it was made or
changed, over the whole story. A group listed as one being is answered as the group usually is.

**General rules**
- Every answer other than `not_shown` or `not_applicable` has one short line of evidence: a fact or quotation from the files.
- `not_shown` when the files do not say. Never infer one answer from another: a being that speaks need not have bonds, and a being that is badly treated
  need not be shown to feel.
- Two answers equally good: choose, and say so in `doubts`.

## A. What it is
| Field | Values |
|---|---|
| `kind` | `human` · `part_human` (human mixed with another kind) · `animal` · `other` (alien, supernatural, machine) · `plant` · `microbe` |

## B. What it can do, as the work shows it (`yes` · `no` · `disputed` within the work · `not_shown`)
| Field | Yes when |
|---|---|
| `feels` | it is shown in pain, fear, pleasure, grief or anger |
| `knows_itself` | it thinks about itself: asks what it is or where it comes from, knows it will die, compares itself with others |
| `plans` | it pursues aims of its own by steps, beyond hunting, fleeing or obeying |
| `uses_language` | it speaks, signs or writes, or answers what is said to it with understanding beyond commands |
| `has_bonds` | it is attached to a particular other (not only to a master who feeds it) |

## C. Who treats it as somebody
"Somebody" is a being whose own wishes and good count for themselves. "Something" is an instrument, a specimen, a product or a pest.
| Field | Values |
|---|---|
| `by_characters` | `all` treat it as somebody · `divided` · `none` do · `not_at_issue` (nobody's treatment of it shows either) |
| `deniers` | who treats it as something, by name or role; `[]` if nobody |
| `by_the_work` | how the telling itself treats it, whatever the characters say: `somebody` (we are given its point of view, its reasons or its loss as a loss) · `something` (only a danger, a tool or a spectacle) · `both` (changes or is left open) · `not_shown` |

Being harmed or used is not in itself evidence for `by_the_work`: say how the work shows it.

## D. Use
| Field | Values |
|---|---|
| `made_to_be_used` | was it made or changed so that others could use it? `yes` · `partly` (also for its own good or out of curiosity) · `no` · `not_shown` |
| `made_for` | list: `labour` · `fighting` · `body_parts` · `food_or_material` · `spectacle_or_sale` · `experiment` · `reproduction` · `company` (a child, partner, pet or copy of somebody) · `its_own_good` · `other` · `none_stated` |
| `used` | do others in fact use it for their ends? `yes` · `attempted` · `no` · `not_shown` |
| `used_by` | who, by name or role; `[]` |
| `agrees_to_use` | `yes` · `no` · `cannot` (not able to agree or refuse) · `changes` · `not_shown` · `not_applicable` (not used) |

## E. Control
| Field | Values |
|---|---|
| `out_of_control` | is it at some point out of the control of those who made or keep it? `yes` · `attempted` · `no` (control holds) · `never_controlled` (nobody tries to keep it) · `not_shown` |
| `how` | list: `escapes` · `is_let_out` · `disobeys` · `attacks_maker_or_keeper` · `attacks_others` · `multiplies_or_spreads` · `none` |
| `shown_as` | how the work shows its being out of control: `threat` · `liberation` · `both` · `neither` · `not_applicable` (it is not). Answer for every being, also one without a will of its own: an animal's escape can be a liberation |
| `blamed` | list of whom the work holds responsible for what goes wrong with it: `the_being` · `its_maker` · `its_user_or_keeper` · `whoever_let_it_out` · `nobody` · `not_applicable` (nothing goes wrong) |

## Output: one `<imdb_id>.json` per work
```json
{"imdb_id": "tt0000000",
 "beings": [{"id": "XX", "kind": "animal", "feels": "yes", "knows_itself": "not_shown", "plans": "no", "uses_language": "no", "has_bonds": "yes",
   "by_characters": "divided", "deniers": ["the director"], "by_the_work": "both",
   "made_to_be_used": "yes", "made_for": ["labour"], "used": "yes", "used_by": ["the company"], "agrees_to_use": "cannot",
   "out_of_control": "yes", "how": ["escapes"], "shown_as": "both", "blamed": ["its_maker"],
   "evidence": {"feels": "...", "plans": "..."}}],
 "doubts": []}
```
`evidence` has one line for every field of B, `by_characters`, `by_the_work`, `made_to_be_used`, `used`, `out_of_control` and `shown_as` whose value is not
`not_shown` or `not_applicable`. No null.
