# Sheet: how the work regards a being

For each being listed with your works, say how the work regards it: as somebody, as something, or both. "Somebody" is a being whose own good and wishes count for
themselves. "Something" is a thing: an instrument, a specimen, a product, a pest, a piece of scenery. This is about how the being is regarded, not about what kind of
being it is or how clever it is. An animal can be somebody and a human being can be something.

**General rules**
- Judge only from the files. Not from memory of the work, nor from what such beings are usually like.
- `not_shown` when the files do not say. It is a good answer and will be common. **Never infer that a being is regarded as something from silence.**
- **These are no evidence for either side:** that the being is dangerous, hostile, ugly or a villain; that it is harmed, used or badly treated by characters; that it speaks or
  is intelligent; that the work approves or disapproves of what it does. A being may be dangerous and be regarded as somebody; a harmless one may be regarded as something.
- **Time:** from when it was made or changed to the end of the story. Changed back: the time it was changed, and what follows from it. Changed more than once: from the first
  change. A group is answered as a whole; if a member stands apart, say so in `doubts`.
- If the files show that the being was never made or changed at all, answer `applies: no` and nothing else for it.
- Two answers equally good: choose, and say so in `doubts`.

## A. Six signs (`yes` · `no` · `not_shown`)
`yes`: the files report it. `no`: the files report the opposite, a moment where the telling shows that this does not count for this being. Otherwise `not_shown`.

| Field | Yes when | No when, for example |
|---|---|---|
| `perspective` | the telling takes its point of view: we are with it on its own, see or hear as it does, or learn what something is like for it | it is only ever seen from outside, and the files say so |
| `wishes` | what it wants, or what is good for it, is presented as counting | its wishes are raised and passed over as of no account by the telling |
| `suffering` | its pain, fear or distress is presented as mattering in itself | its pain is played as spectacle, comedy or a technical matter |
| `relationships` | it is a party in a relationship that matters to it or to the other for its own sake (affection, friendship, family, loyalty) | an attachment to it is presented as a mistake about a thing |
| `loss` | its death or loss is, or would be, a loss in itself | its destruction is presented as clearing away or breaking a thing |
| `welfare` | the work cares how it fares, apart from its use or danger to others | it matters only as far as it serves or threatens others, and the files say so |

## B. The answer
| Field | Values |
|---|---|
| `by_the_work` | how the telling itself regards it, over the whole story: `somebody` (at least one sign is `yes`) · `something` (at least one sign is `no`, and none is `yes`) · `both` (the telling itself is divided, or changes) · `not_shown` (no sign either way) |
| `at_first` | the same, for the first part of its story: `somebody` · `something` · `both` · `not_shown` |
| `by_the_end` | the same, for the last part of its story |
| `turn` | if `at_first` and `by_the_end` differ: the event with which it changes, in one line. Else `none` |
| `by_characters` | `all` who deal with it treat it as somebody · `divided` · `none` does · `not_at_issue` (their dealings show neither: an enemy fought as an enemy, for example) · `not_shown` |
| `deniers` | who treats it as something, by name or role; `[]` |
| `recognisers` | who treats it as somebody, by name or role; `[]` |

## Output: one `<imdb_id>.standing.json` per work
```json
{"imdb_id": "tt0000000",
 "beings": [
  {"id": "XX", "applies": "yes", "perspective": "yes", "wishes": "not_shown", "suffering": "yes", "relationships": "not_shown", "loss": "no", "welfare": "not_shown",
   "by_the_work": "both", "at_first": "something", "by_the_end": "somebody", "turn": "the keeper sees it mourn",
   "by_characters": "divided", "deniers": ["the director"], "recognisers": ["the keeper"],
   "evidence": {"perspective": "...", "suffering": "...", "loss": "...", "by_the_work": "...", "by_characters": "..."}},
  {"id": "YY", "applies": "no", "evidence": {"applies": "..."}}],
 "doubts": []}
```
`evidence`: one short fact or quotation from the files for every sign that is `yes` or `no`, for `by_the_work` unless `not_shown`, and for `by_characters` unless `not_shown` or
`not_at_issue`. No null.
