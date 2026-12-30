# Sheet: what happens in the research of a work

For each work, `about.json` names the research to ask about. Take all of it together and record what happens in the story. Do not record whether the work approves.

## The questions

| Question | |
|---|---|
| `finds_out` | the research learns something, or tries to |
| `makes_or_changes` | it creates or alters a living being, a person, a germ, a substance or a device |
| `tried_on_somebody` | something is tried on people, or on beings the story treats as somebody |
| `subjects_hurt` | those it is tried on, or who are studied, are hurt in body or mind, or die |
| `without_agreement` | they are forced, held, deceived, not told, or unable to agree |
| `researcher_hurt` | those who do the research are hurt in body or mind by it, or die of it |
| `animals_hurt` | animals are hurt or killed in it |
| `others_hurt_later` | others are hurt by what comes of it: an escape, a product, a use, a revenge |
| `used_by_others` | somebody else takes the finding or the product for an end of their own |
| `good_comes` | somebody is helped by the finding or the product |
| `blocked` | somebody forbids, stops, hides or destroys the research or its finding |
| `risk_only` | a danger is feared or warned of and does not happen |

For each:
- `answer`: `yes` · `no` · `not_told`. **`no` only when the files show or say that it does not happen.** When they are silent, it is `not_told`.
- `basis`: `shown` (it happens in the story, past events included) · `said` (somebody only says it) · `none`, only with `not_told`;
- `evidence`: the scene or line, with its source in the files; `"none"` only with `not_told`.

Count harm that the files tell even when nobody in the story blames the research, and even when a summary mentions it in passing. The illness that the research studies is not a harm of the research.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "research": "one or two sentences: who does what, to learn what",
  "answers": {"finds_out": {"answer": "…", "basis": "…", "evidence": "…"}, "…": {}},
  "doubts": ["one line each, with the alternative"]
}
```

All twelve questions, with these names. No null; empty lists are `[]`.
