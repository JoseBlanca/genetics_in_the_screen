# Sheet: what a work says for or against research

For each work, `about.json` names the research to ask about: `research` says the kind, and `named` lists who does what in it. Record every **objection** and every **approval** that the work holds about **that research**. Do not judge the research yourself, nor whether the work is right.

An objection says or shows that something about the research is wrong, dangerous or not to be done. An approval says or shows that something about it is good, right or worth its cost. Look for both with the same care. A work may have several of each, or none.

**What belongs to it.** The things in `named`, and what is plainly part of the same undertaking. `named` is a list to find the research by, not a judgement, and it may be short of something. Other things in the story (police work, trade, ordinary care, another science) stay out, however strongly the work objects to them.

## 1. The target: what exactly is objected to, or approved

| Target | What it is |
|---|---|
| `finding_out` | seeking or learning the thing, as such, whatever the way it is done |
| `holding` | that the finding exists, or that anybody has it |
| `publishing` | making the finding known |
| `hiding` | keeping it, or the research, from others |
| `method_limits` | that this way of knowing cannot reach the thing, misses what matters, or gives a false answer |
| `means` | how it is sought: what is done to people, animals or things, the risk taken, the rules broken |
| `making` | that something, living or not, is created or altered at all |
| `later_use` | what is done afterwards with the finding or the product, by the researchers or by others |
| `unclear` | the files do not show which |

The order of the list means nothing. Choose by what the passage is about, not by what else is wrong in the story. A bad result is not by itself an objection to everything that led to it. When one passage has two targets, the second goes in `also`. When you cannot tell the target from the files, it is `unclear`.

**When two seem to fit,** ask the question and take the answer:

| Between | Ask | Yes | No |
|---|---|---|---|
| `making`, `means` | Would the work still say it if those it is done to had agreed and come to no harm? | `making` | `means` |
| `making`, `later_use` | Would it still say it if the thing were never used on purpose? (A thing that escapes was not used.) | `making` | `later_use` |
| `holding`, `later_use` | Is the finding wrong, or good, whoever has it and whatever they do with it? | `holding` | `later_use`: what counts is what somebody does or would do |
| `publishing` or `hiding`, `later_use` | Is letting it be known, or not, what is argued over? | `publishing` or `hiding` | `later_use` |
| `finding_out`, `means` (a place or thing off limits) | Is the matter knowing about it, and not entering or disturbing it? | `finding_out` | `means` |
| `finding_out`, `later_use` (a remedy sought) | Is it the search that is praised or blamed, and not the healing? | `finding_out` | `later_use` |
| `means`, `later_use` (a remedy tried) | Is it the way of treating, and not that it heals or fails to? | `means` | `later_use` |
| `method_limits`, `means` (a wrong result) | Could this way of knowing not have got it right, even done with care? | `method_limits` | `means` |

## 2. Each entry

- `kind`: `objection` or `approval`;
- `target`: one of the list; `also`: a list of others, or `[]`;
- `how`: `said` (somebody says it, or a title, narrator or caption) or `shown` (events carry it: what is rewarded, punished, undone or mourned);
- `who`: who says it, or `the work` when it is only shown;
- `work`: `backs` (the work takes this side) · `rejects` (it answers, mocks or disproves it) · `leaves_open` (it takes no side, or gives both some right);
- `weight`: `central` (the plot or the ending rests on it) or `passing`;
- `passage`: the line, or the scene with its source in the files. **No passage, no entry.**

One point is one entry, however many lines or people make it. An objection and its reverse (against hiding, for telling) are one point: enter it as the objection to `hiding` when something is being hidden, otherwise as the approval of `publishing`. When the work treats two of the speakers differently, make two.

What a character says is not yet what the work holds: that is what `work` is for. A review's opinion is not the work's. An objection to something that is only alleged counts, and `work` says whether the story bears it out. No entry for: a plain step of the plot with no value given to it; a complaint about the researcher as a person, or about credit and fame; a villain's mere pleasure in the work.

## 3. Three answers for the work

- `main_objection`: the target of the objection that counts most **among those the work backs**; `none` when it backs none. A central one goes before a passing one. Among several central ones, take the one that the ending turns on; if the ending carries two, the one that more of the work is about, and name the other in `doubts`.
- `main_approval`: the same for approvals.
- `harmless_finding`: does the work itself say, or show with a value given to it, how it sees finding out the same thing with nobody harmed, nobody forced and nothing done with it?
  - `approves` or `objects`, only with a passage about finding out itself;
  - `silent` when the work does not say. This is a full answer. Harmless study that is only shown, without remark, is `silent`, and so is a question that the characters argue over and the work leaves open. **Never work it out from the rest of the story.**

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
