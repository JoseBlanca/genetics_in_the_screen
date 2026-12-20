# The categories of a code review

A reviewer reads the section for its category and the parts of `.claude/skills/coding/SKILL.md`
it names. The rules are there with their reasons; what is here is what to look for and how.

## method

Does the code compute what the curator decided, on the real tables?

- Go through the decision statement by statement: which works go in, what the unit is, how each
  variable is grouped, which statistic is computed. For each statement find the code that makes it
  true and the test that fails if it stops being true. A statement with no code, or code with no
  test, is a finding.
- Run the analysis on the real tables and look at the output. Pick three works, read their rows
  in `results/codings/` (and their entries when needed), and work out by hand where each should
  land; check that it does.
- Look for what the code does that the decision does not say: a threshold, a grouping of values,
  a filter, an early return. Each is either a gap in the decision or a defect in the code; say
  which you think.
- Recompute one headline number another way, with a few lines of your own in your scratch folder
  or with a different library, and compare.

## counting

The section "Counting right" of the coding skill. This category guards the first goal of the
project.

- Count the works at each step, from the tables read to the table written, and explain every
  difference by a reason the code records. A difference with no recorded reason is a finding.
- Read every path that drops or merges rows: a filter, a `continue`, a join, a `groupby`, a
  `dropna`, a `set`, a dict built from rows (a later row overwrites an earlier one with the same
  key).
- Sentinels: is each one (`not_applicable`, `not_stated`, `not_rated`, `pending`, `unknown`)
  kept, excluded with a count, or turned silently into a missing value or a category it is not?
- Multi-valued fields: does a work with two values count under both, and does the table say that
  the totals exceed the works?
- Nested tables: is every number over the unit it says (works, actions, units)? Is a statistic
  over actions or participants weighted by the works that have many of them without saying so?
- Series and their arcs (`units.csv`): counted as the decision says?

## tests

Can each test fail, and are the numbers the change claims true?

- For every test of the change, copy the code it guards into your scratch folder, break it there
  (flip a comparison, drop a branch, return early) and run the test against the copy. A test that
  still passes guards nothing.
- The ways a fixture hides a defect: a condition no row reaches; rows that are all alike, so two
  rules give the same result; no sentinel, no multi-valued row, no unmatched join.
- Expected values are literals from a hand count or an independent program. A test that computes
  its expectation with the code under test is a finding.
- Every number a docstring, a comment or the report gives about the change (works, rows,
  percentages) is computed again, not read again.

## conventions

Read only. The sections "The shape of a script", "The tables, in and out", "Errors", "Types,
names and defaults" and "Dependencies" of the coding skill, minus what ruff and ty already report.

- Errors: an `except` that returns a default, skips or logs and goes on; a `dict.get` with a
  default where a missing key is a defect; an input error whose message does not name the file,
  the row and the value.
- Names: a name that does not say what the value is, a function not named with a verb from the
  table, the same thing under two names.
- Output files: sorted rows, fixed columns and digits, provenance in the README; would a second
  run give the same bytes?
- The project's rules: entries changed only through `update_entry.py`, downloads only through
  `webget.py`, a new runtime dependency the curator did not approve.
