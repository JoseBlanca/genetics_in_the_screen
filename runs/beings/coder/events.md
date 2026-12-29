# Sheet: what is done with a being, what it does, and how the work judges it

For each being listed with your works, answer three groups of questions. They are independent: a being can be dangerous without rebelling, rebel without being dangerous,
be in the right when it breaks away and in the wrong in what it does next. Never infer one answer from another.

**General rules**
- Judge only from the files. Not from memory of the work, nor from what such beings are usually like.
- `no` when the files tell enough of its story that it would be there if it happened. `not_shown` when they tell too little to say. Both are good answers.
- The questions hold for every being, also one without a will of its own: an animal can escape, and a work can approve of it.
- **Time:** from when it was made or changed to the end of the story, the story's past included. Changed back: the time it was changed, and what follows from it. Changed more
  than once: from the first change. A group is answered as a whole; if a member stands apart, say so in `doubts`.
- **Controller:** whoever made, owns, keeps, holds captive or commands it.
- If the files show that the being was never made or changed at all, answer `applies: no` and nothing else for it.
- Two answers equally good: choose, and say so in `doubts`.

## A. Use
| Field | Values |
|---|---|
| `made_for_others` | was it made or changed to serve somebody else's purposes? `yes` · `partly` (also for its own good, or out of curiosity) · `no` (for its own good, by accident, by an infection nobody aimed at it) · `not_shown` |
| `made_for` | list: `labour` · `fighting` · `body_parts` · `food_or_material` · `spectacle_or_sale` · `experiment` · `reproduction` · `company` (a child, partner, pet or copy of somebody) · `power_or_mission` · `its_own_good` · `other` · `none` (an accident or an infection) · `not_shown` |
| `used` | do others in fact use it for their ends, whatever it was made for? `yes` · `no` · `not_shown` |
| `use_attempted` | does somebody plan or try a use of it that does not come about? `yes` · `no` · `not_shown` |
| `confined` | is it held captive, caged or kept from leaving? `yes` · `no` · `not_shown` |
| `can_refuse` | is it able to agree to or refuse its use? `yes` · `no` (it cannot understand, or its will is taken away) · `not_shown` · `not_applicable` (no use, made, tried or planned) |
| `answer` | what it does about its use: `agrees` · `refuses` · `changes` · `not_shown` · `not_applicable` (cannot, or no use) |

## B. What happens (`yes` · `attempted` · `no` · `not_shown`)
| Field | Yes when |
|---|---|
| `controlled` | somebody at some time holds, keeps or commands it (only `yes` · `no` · `not_shown`) |
| `escapes` | it gets out of confinement by its own act |
| `released` | somebody else lets it out or frees it |
| `disobeys` | it acts against an order |
| `refuses_function` | it will not do or be what it was made or kept for, whether or not it leaves |
| `rebels` | it turns against its controller |
| `harms_controller` | it kills, wounds or ruins a controller |
| `harms_innocents` | it kills, wounds or ruins others who have done nothing to it |
| `harms_opponents` | it kills, wounds or ruins others who attack it or whom it fights |
| `other_loss` | it gets out of control in another way: it spreads, grows, malfunctions, or cannot master its own body or powers. Say how in `other_loss_what` (else `none`) |

## C. How the work judges it
What the telling itself holds, by how it frames the act, what it lets come of it and whom it puts in the right; not what a character thinks.
`approved` · `condemned` · `divided` (some of both, or argued without being settled) · `no_side` (shown, and the work takes no side) · `not_shown` (the files do not tell how the work sees it) · `not_applicable`
(it does not happen).

| Field | What is judged |
|---|---|
| `judge_making` | the decision to make or change it (`not_applicable`: nobody decided it) |
| `judge_use` | its use, or its confinement |
| `judge_breaking_away` | its own escape, disobedience, refusal or rebellion, apart from any harm it does |
| `judge_release` | its release by somebody else |
| `judge_harm_controller` | the harm it does to a controller |
| `judge_harm_innocents` | the harm it does to innocent others |

| Field | Values |
|---|---|
| `consequences` | what comes of its getting out of control, or of its breaking away or release: `good` · `bad` · `both` · `none` · `not_shown` · `not_applicable` (it never does) |
| `danger` | at some moment the work presents it as a danger to others: `yes` · `no` · `not_shown` |
| `wronged` | at some moment the work presents it as wronged: `yes` · `no` · `not_shown` |
| `out_of_control_as` | taken as a whole, its being out of anybody's control is presented as `threat` · `liberation` · `both` · `neither` · `not_shown` · `not_applicable` (always under control). Answer also for a being that nobody ever controlled |
| `blamed` | list of whom the work holds responsible for the harm **it does**: `itself` · `maker` · `user_or_keeper` · `releaser` · `other` · `nobody` · `not_shown` · `not_applicable` (it does no harm) |

## Output: one `<imdb_id>.events.json` per work
```json
{"imdb_id": "tt0000000",
 "beings": [
  {"id": "XX", "applies": "yes", "made_for_others": "yes", "made_for": ["labour"], "used": "yes", "use_attempted": "no", "confined": "yes", "can_refuse": "not_shown", "answer": "not_shown",
   "controlled": "yes", "escapes": "yes", "released": "no", "disobeys": "no", "refuses_function": "no", "rebels": "no", "harms_controller": "no", "harms_innocents": "attempted",
   "harms_opponents": "no", "other_loss": "no", "other_loss_what": "none",
   "judge_making": "condemned", "judge_use": "condemned", "judge_breaking_away": "approved", "judge_release": "not_applicable", "judge_harm_controller": "not_applicable",
   "judge_harm_innocents": "no_side", "consequences": "both", "danger": "yes", "wronged": "yes", "out_of_control_as": "both", "blamed": ["maker"],
   "evidence": {"made_for_others": "...", "used": "...", "confined": "...", "escapes": "...", "harms_innocents": "...", "judge_making": "...", "judge_use": "...",
     "judge_breaking_away": "...", "judge_harm_innocents": "...", "danger": "...", "wronged": "...", "out_of_control_as": "..."}},
  {"id": "YY", "applies": "no", "evidence": {"applies": "..."}}],
 "doubts": []}
```
`evidence`: one short fact or quotation from the files for `made_for_others` (`yes`, `partly`); for `used`, `use_attempted`, `confined`, `danger` and `wronged` when `yes`; for every event of B but
`controlled` when `yes` or `attempted`; for every judgement of C that is `approved`, `condemned` or `divided`; and for `out_of_control_as` when `threat`, `liberation` or `both`. One line may serve
several fields: repeat it. No null.
