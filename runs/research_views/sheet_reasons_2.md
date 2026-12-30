# Sheet: what a work says for or against research

For each work, `about.json` names the research to ask about. Record every **objection** and every **approval** that the work holds about it. Do not judge the research yourself, nor whether the work is right.

An objection says or shows that something about the research is wrong, dangerous or not to be done. An approval says or shows that something about it is good, right or worth its cost. Look for both with the same care. A work may have several of each, or none.

## 1. The target: what exactly is objected to, or approved

| Target | What it is |
|---|---|
| `later_use` | what is done afterwards with the finding or the product, by the researchers or by others |
| `making` | creating, altering or treating something, living or not, as part of the research |
| `means` | how it is sought: what is done to people, animals or things, the risk taken, the rules broken |
| `telling` | making it known, or keeping it hidden |
| `holding` | that the finding exists, or that anybody has it |
| `finding_out` | seeking or learning the thing, as such, whatever the way it is done |
| `unclear` | the files do not show which |

- The order of the list means nothing.
- Choose by what the passage is about, not by what else is wrong in the story. When one passage has two targets, the second goes in `also`.
- A bad result is not by itself an objection to everything that led to it. Ask what the work holds against what.
- When you cannot tell the target from the files, it is `unclear`.

## 2. Each entry

- `kind`: `objection` or `approval`;
- `target`: one of the list; `also`: a list of others, or `[]`;
- `how`: `said` (somebody says it, or a title, narrator or caption) or `shown` (events carry it: what is rewarded, punished, undone or mourned);
- `who`: who says it, or `the work` when it is only shown;
- `work`: `backs` (the work takes this side) · `rejects` (it answers, mocks or disproves it) · `leaves_open`;
- `weight`: `central` or `passing`;
- `passage`: the line, or the scene with its source in the files. **No passage, no entry.**

What a character says is not yet what the work holds: that is what `work` is for. A review's opinion is not the work's. A plain step of the plot, with no value given to it, is no entry.

## 3. Three answers for the work

- `main_objection`: the target of the objection that counts most **among those the work backs**; `none` when it backs none.
- `main_approval`: the same for approvals.
- `harmless_finding`: does the work itself show or say how it sees finding out the same thing with nobody harmed, nobody forced and nothing done with it?
  - `approves` or `objects`, only with a passage;
  - `silent` when the work does not say. This is a full answer. **Never work it out from the rest of the story.**

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "entries": [{"kind": "…", "target": "…", "also": [], "how": "…", "who": "…", "work": "…", "weight": "…", "passage": "…"}],
  "main_objection": "…",
  "main_approval": "…",
  "harmless_finding": {"answer": "…", "passage": "…"},
  "doubts": ["one line each, with the alternative"]
}
```

`passage` is `"none"` when the answer is `silent`. No null; empty lists are `[]`.
