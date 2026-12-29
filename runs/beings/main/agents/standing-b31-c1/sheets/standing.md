# Sheet: how the work regards a being

For each being listed with your works, say how the work regards it: as somebody, as something, as both, or that the files tell too little to say. "Somebody" is a being whose
own good and wishes count for themselves. "Something" is a thing: an instrument, a specimen, a product, a pest, a mere danger, a piece of scenery. This is about how the being is
regarded, not about what kind of being it is or how clever it is. An animal can be somebody and a human being can be something.

**General rules**
- Judge only from the files. Not from memory of the work, nor from what such beings are usually like.
- **Three answers, kept apart.** `yes`: the files report it. `no`: the files tell a moment where it would show (the table names them), and it does not: the being is there only for what it
  does to others or for others. `not_shown`: they tell no such moment, or so briefly that nothing can be said. No answer is better than another, and none is expected to be common or rare.
- **These are no evidence for either side:** that the being is dangerous, hostile, ugly or a villain; that characters harm, use or badly treat it; that it speaks or is intelligent; that the
  work approves or disapproves of what it does. A being may be dangerous and be regarded as somebody; a harmless one may be regarded as something.
- **Whose view:** the telling's. A character's words count as the telling's when it sides with that character or lets events bear them out; otherwise they belong to `by_characters`.
- **Time:** from when it was made or changed to the end of the story. Changed back: the time it was changed, and what follows from it. Changed more than once: from the first
  change. A group is answered as a whole, without the members listed apart; if another member stands apart, say so in `doubts`.
- If the files show that the being was never made or changed at all, or was only planned or ordered, answer `applies: no` and nothing else for it.
- **A villain** is no exception: being one is no sign either way. A villain is `something` only if the files tell enough of them and still give nothing of what they want, fear or are for their own sake.
- Two answers equally good: choose, and say so in `doubts`.

## A. How much is told
`told`: `much` (a run of events in which it takes part) · `some` (one or two events told with some detail) · `barely` (it is named, or told in a line).

## B. Six signs (`yes` · `no` · `not_shown`)
| Field | Yes when | The moment where it would show |
|---|---|---|
| `perspective` | the telling takes its point of view: we are with it on its own, see or hear as it does, or learn what something is like for it | events told with some detail in which it takes a main part |
| `wishes` | what it wants, or what is good for it, is presented as counting | something is decided about it or done with it |
| `suffering` | its pain, fear or distress is presented as mattering in itself | it is hurt, frightened or held captive |
| `relationships` | it is a party in a relationship that matters to it or to the other for its own sake (affection, friendship, family, loyalty). Loved by one person only: `yes`, unless the telling presents that as a mistake about a thing | somebody lives with it, raises it or works with it |
| `loss` | its death or loss is, or would be, a loss in itself | it dies, is destroyed or is lost. `no` when that is told only as the end of a danger, or as breaking or clearing away a thing |
| `welfare` | the work cares how it fares, apart from its use or danger to others | what becomes of it, or how it lives, is told |

## C. The answer
| Field | Values |
|---|---|
| `first_sign` | the first event of its story in which one of the six signs is `yes`, in one line; `from_the_start` if it was already so before it was made or changed, or when it first appears; `none` if no sign is `yes` |
| `by_the_work` | how the telling regards it, over the whole story: `somebody` (its own side shows and counts; at least one sign is `yes`) · `something` (the files tell enough of it for its own side to show, and it appears only as a danger, a tool, a product or the like; at least one sign is `no`, none is `yes`, and `told` is not `barely`) · `both` (at least one sign is `yes`, and the telling itself is divided or changes; do not alter a sign to fit it: the other side may show in no sign) · `not_shown` (the files tell too little) |
| `appears_as` | when `something` or `both`, list what it appears as: `danger` · `tool` · `product` · `specimen` · `spectacle` · `food_or_material` · `scenery` · `other`. Otherwise `[]` |
| `at_first` | the same four answers as `by_the_work`, for the first part of its story |
| `by_the_end` | the same, for the last part of its story |
| `turn` | only when `at_first` and `by_the_end` are both shown and differ: the event with which it changes, in one line. Else `none`. One part `not_shown` is no turn |
| `by_characters` | of those who deal with it otherwise than by only fighting it: `all` treat it as somebody · `divided` · `none` does (they treat it as a thing or a product) · `not_at_issue` (it is only fought, or their dealings show neither) · `not_shown`. Harming or using it does not by itself show that they take it for a thing |
| `deniers` | who treats it as something, by name or role; `[]` |
| `recognisers` | who treats it as somebody, by name or role; `[]` |

## Output: one `<imdb_id>.standing.json` per work
```json
{"imdb_id": "tt0000000",
 "beings": [
  {"id": "XX", "applies": "yes", "told": "much", "perspective": "yes", "wishes": "not_shown", "suffering": "yes", "relationships": "not_shown", "loss": "no", "welfare": "not_shown",
   "first_sign": "the keeper sees it mourn", "by_the_work": "both", "appears_as": ["specimen"], "at_first": "something", "by_the_end": "somebody", "turn": "the keeper sees it mourn",
   "by_characters": "divided", "deniers": ["the director"], "recognisers": ["the keeper"],
   "evidence": {"perspective": "...", "suffering": "...", "loss": "...", "by_the_work": "...", "by_characters": "..."}},
  {"id": "YY", "applies": "no", "evidence": {"applies": "..."}}],
 "doubts": []}
```
`evidence`: one short fact or quotation from the files for every sign that is `yes` or `no` (for `no`, the moment where it would show), for `by_the_work` unless `not_shown`, and for
`by_characters` unless `not_shown` or `not_at_issue`. `doubts`: a list of texts. No null.
