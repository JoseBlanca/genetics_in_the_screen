---
name: reviewing-code
description: How code is reviewed in Genetics on Screen and what is done with the findings. In this project use it, not the built-in code-review skill. Use it when a piece of code that produces numbers the curator will read (an analysis, a table, a derivation) is finished and before its results are reported, or when the curator asks for a review. The session sends one code-reviewer subagent per category, each with a fresh context, then checks every finding and has the ones that hold fixed.
---

# Reviewing code

Whoever wrote a piece of code cannot review it: they know what it was meant to do and read that
into it. So the review is done by subagents that start with nothing but the code, the decision it
carries out and the `coding` skill, one per category. The session that asked for the review sends
them out and acts on what they find.

## Before sending the reviewers

1. Fix the scope: the files and functions that changed, what calls them and what they call.
2. Find the decision the code carries out: the curator's words in the conversation, the README of
   the analysis, the coder sheets that define the columns it reads.
3. Run the checks of the `coding` skill once and keep the output, so that no reviewer spends its
   time on what ruff prints.
4. Note what the reviewers cannot know from the code: a ruling the curator gave, a column that is
   known to be incomplete, a later task that adds what looks missing. Most wrong findings come
   from missing context.

## The categories

Each is described in `categories.md`, beside this file. All four run on every review, in
parallel, in one message.

| category | what it asks |
|---|---|
| `method` | does the code compute what the curator decided, on the real tables |
| `counting` | can a work be lost, counted twice or put in the wrong cell |
| `tests` | can each test fail, and are the numbers claimed true |
| `conventions` | errors, names, types, formats, dependencies, the project's rules; read only |

The subagent is `code-reviewer`. Its prompt gives the category, the files in scope, the decision
and where it is written, the output of the checks, and the context of step 4. The data tables in
`results/` and `works/` are not all in git, so reviewers work in the main checkout, not in a
worktree. Each gets its own scratch folder, `runs/review_<YYYY-MM-DD>_<category>/`, for its
scripts and copies; one that changes code to try something changes a copy in that folder, never
the file in `code/`. The scratch folders are deleted when the review is over.

## Acting on the findings

The session acts on the reports; it does not hand the curator a list.

A finding is taken seriously: the reviewer read the code as its next maintainer will, and often
ran the case. Nor is it the law: a reviewer can lack context or misread a line. So each finding is
checked:

1. Open the line, run the case, read the decision it cites.
2. Decide:
   - It holds: fix it, with a test that fails first. The suggested fix is a suggestion.
   - It holds and the fix changes a number the curator reads, or the method: a question to the
     curator, in plain language with the example works, and a recommendation.
   - It does not hold: say why, with what was checked and what the reviewer lacked.
3. A finding that a work can be lost or counted twice is never closed on a doubt. When it can be
   neither confirmed nor refuted, send the reviewer the missing context and ask again.

Fix one finding at a time with the smallest change, and run all the checks again at the end. When
a finding shows that the `coding` skill allowed the defect, the skill is corrected too.

## What the curator gets

A short reply: what was reviewed, what was found that mattered and is fixed, each finding not
taken with its reason in a line, and any decision that is theirs.
