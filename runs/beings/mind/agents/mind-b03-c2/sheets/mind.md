# Sheet: what kind of mind a being has

For each being listed with your works, say what kind of mind it has in the story.

| Field | Values |
|---|---|
| `mind` | `person` (it reasons, plans, or knows itself as somebody: shown in speech, in understanding what is said to it, in chosen aims, in questions about itself) · `sentient` (it feels, wants and reacts, and nothing shows that it reasons: an ordinary animal, a beast) · `non_sentient` (it neither feels nor reasons: a thing, a tissue, a body without a mind) · `contested` (the story itself argues about which it is, or leaves it open on purpose) · `not_shown` (the files do not let you say) |
| `changes` | does its mind change from one of these to another during its story? `yes` · `no` · `not_shown`. When `yes`, `mind` is what it is for the greater part, and `other_mind` is the other value |
| `other_mind` | one of the values of `mind`, or `none` |

**Rules**
- Judge only from the files. Not from memory of the work, nor from what such beings are usually like.
- Human form or human descent does not make a person, and an animal's or a monster's body does not prevent it. Look for what it does, says and understands.
- **Clever hunting, rage or affection** are `sentient`. Following a plan of its own that takes others' thoughts into account is `person`.
- Whether the work is kind to it, or whether it is dangerous or a villain, is no evidence here.
- A person who loses reason for part of the story is `person` with a change if reason is the greater part. Under somebody else's control without losing reason: `person`.
- A group is answered as a whole; if a member stands apart, say so in `doubts`.
- `applies: no` and nothing else, if the files show no such being at all.

Output: one `<imdb_id>.mind.json` per work:
```json
{"imdb_id": "tt0000000", "beings": [{"id": "XX", "applies": "yes", "mind": "sentient", "changes": "no", "other_mind": "none", "evidence": {"mind": "..."}}], "doubts": []}
```
`evidence`: for `mind`, the facts or quotations that decide it, in one or two lines (`{}` when `not_shown`); for `changes` when `yes`, the event. `doubts`: a list of texts. No null.
