# Sheet: one warning

You record whether each work carries this warning:

> **Genetics will make {WHO} as property, tools, spare parts or raw material.**

## When it counts
- The story traces the harm to what people do with genetics: making, changing, cloning, breeding or selecting living things. It counts whether or not the
  work makes a point of it, and also when the work never uses genetic words.
- The {WHO_SHORT} were made or changed **in order to be used**. When existing {WHO_SHORT} are only taken and tested or experimented on, it is another warning: not here.
- When the only harm is that they are made into weapons or soldiers, it is another warning. It counts here as well only if they are also treated as property.
- Not when genetics is only a prize people steal or fight over, and not a use the work presents as a rescue.
- A plan counts even if it never happens.
- **No is a valid answer.** Do not stretch a story to find the warning, or add an idea known from the genre that the files do not show.

## Fields
| Field | Values |
|---|---|
| `present` | `yes` · `no` |
| `sentence` | for `yes`: the chain in one plain sentence, what genetics does -> what goes wrong -> who suffers. For `no`: in one sentence, the nearest thing the story has and why it does not count |
| `about` | list, who is made so: `human` · `part_human` · `animal` · `other`; `[]` for `no` |
| `weight` | `central` (the main story or a whole arc depends on it) · `passing` · `not_applicable` |
| `how` | `shown` (it happens) · `voiced` (only said, feared or planned) · `both` · `not_applicable` |
| `stance` | `endorsed` (the work treats the danger as real) · `rejected` (it shows it unfounded) · `open` · `not_applicable` |
| `evidence` | one or two facts or quotations from the files; for `no` it may be `[]` |

## Output: one `<imdb_id>.json` per work
```json
{"imdb_id": "tt0000000", "present": "yes", "sentence": "...", "about": ["human"], "weight": "central", "how": "shown", "stance": "endorsed",
 "evidence": ["..."], "doubts": []}
```
Use `not_applicable` in `weight`, `how` and `stance` when `present` is `no`. No null.
