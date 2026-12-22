---
name: coding
description: How Python is written in Genetics on Screen (Python 3.15, run with uv). Use it before writing or changing any code or test in code/, and give it to every agent that writes code. It covers the order of the work, the shape of a script, reading and writing the tables, counting right in the statistics, errors, types and names, dependencies, tests, the code written before these rules, and the checks to run before the work is called done.
---

# Coding

The project's code is a set of scripts in `code/`, each run as `uv run code/<script>.py`. The
scripts read the entries (`works/entries/<id>.json`), the dossiers and the sources, and the tables
the codification writes (`results/codings/*.csv`). The statistics of the coded works live in
`code/analysis/` and write their results to `results/<analysis>/`. The goals, in order:

1. Every number is right and can be traced to the works it counts: no work dropped, counted twice
   or put in the wrong cell without a record.
2. The code stays simple enough that the curator can trust what it says.
3. Speed comes last. The data is small: two thousand entries and a few thousand coded rows.

When two of these pull apart, the earlier one wins.

Many of the rules below are enforced by the ruff and ty configuration in `pyproject.toml`. A rule
that a lint enforces is given here with its reason and its code. The prose covers what no tool
catches.

## Before the code

The curator decides methodology (`CLAUDE.md`): which works go into an analysis, what counts as a
unit, how a variable is grouped, which statistic or model is used. Code carries out a decision; it
does not make one.

- Read what the analysis stands on: the decision in the conversation or in `docs/`, the coder
  sheets that define the columns (`docs/agent_docs/sheets/`), and the code it calls.
- When a choice the decision leaves open would change a number the curator reads, ask before
  coding, as a numbered decision with the options and a recommendation, and with the plot of an
  example work when the choice is about how works are read. A smaller choice is made, written into
  the analysis's README or header, and named in the report.
- When the decision can be read in two ways that give different numbers, compute both on the real
  tables before asking. A difference of zero settles it; a real difference is the question.

## The order of the work

1. **The test first.** It asserts what the decision gives, as literals, on a table small enough to
   count by hand. It fails before the change: the new function exists with a body that returns a
   wrong value (`()`, `0`, an empty table), so that the test fails on its assertion and not on an
   import. Run it and see it fail. A change that cannot have such a test (a rename, a move) says
   so in the report.
2. **The code**, as small as the task asks.
3. **The checks** at the end of this file, all of them, with their real output.
4. **The report**, and a commit only when the curator asks for one (`CLAUDE.md`: agents never
   commit). No work titles or rulings in a commit subject while blind coders run.

## The shape of a script

- A script is a `main()` that parses its arguments with `argparse`, reads its inputs, calls pure
  functions, writes its outputs and logs, under `if __name__ == "__main__": main()`. Its
  docstring says what it reads, what it writes and how it is run.
- The work is done by **pure functions**: the result depends only on the arguments, the arguments
  are not changed, and there is no I/O and no module state. A chain of them (`rows → rows of
  plot-theme works → count per decade`) is tested with literal inputs and no mocks.
- **Values that leave a function are frozen**: frozen dataclasses (`slots=True`, and
  `kw_only=True` above three fields), tuples, `frozendict` and `frozenset` (3.15), strings,
  numbers, enums. A list built inside a function and returned as `tuple(...)` is fine: what
  matters is that nothing that escapes can be changed.
- **Classes hold data, functions hold behaviour.** No class with mutable state, no inheritance
  except for exceptions and enums, no `Manager`, `Handler`, `Base` or `utils.py`. The concrete
  thing first: no abstract class, registry or option for a second case that does not exist. The
  third copy of a piece of logic becomes a function; the second may stay.
- **No code for a case that does not exist**: no parameter nobody passes, no fallback, no
  backwards compatibility.
- Short functions with early returns. A function longer than a screen, or with more than three
  levels of nesting, is split (C90 caps the complexity at 12).
- **Imports.** `uv run code/x.py` puts the script's own folder on the path, so a script imports
  its neighbours by name (`import codings`). New code does not add `sys.path.insert`; the tests
  get their paths from `pythonpath` in `pyproject.toml`. A script in a subfolder of `code/` cannot import
  a module of `code/` itself (found 2026-12-20), so a script that needs the validator or another
  shared module lives in `code/`. A folder of code is never named after a
  module of the standard library (`statistics`, `random`, `csv`), because it would shadow it.
- **The project's own rules hold for code too:** entries are changed only through
  `code/update_entry.py` and added through `code/add_entry.py`; downloads go only through
  `code/webget.py`; the curator's website (`/Users/jose/webs/web_jblanca`) is never touched.

## The tables, in and out

- **Each table is read in one place.** One function per table turns each column into its type:
  identifiers stay `str`, closed sets become a `StrEnum`, the `|`-separated lists become tuples,
  counts become `int`. A value that the closed set does not have is an error that names the file,
  the row and the value, not a new category. A missing column is an error, and so is a duplicate
  key where the table has one row per key.
- **Sentinels are values** (no-null policy). The tables say `not_applicable`, `not_stated`,
  `not_rated`, `not_checked`, `pending`, `none`, `unknown`, and each means something different:
  `not_applicable` (the question does not arise) is not `not_stated` (the work does not say). They
  are members of the column's enum, never turned into `None`, `NaN` or an empty string. A
  statistic that leaves them out says so, and counts them.
- **"Not given" in Python code** (an argument the caller left out, where `None` would be a real
  value) is a 3.15 `sentinel`: `NOT_GIVEN = sentinel("NOT_GIVEN")` at the top of the module,
  compared with `is`, never tested by truth.
- **Every result file is reproducible.** CSV or JSON under `results/<analysis>/`, UTF-8, `\n`
  line ends, a fixed column order, rows sorted by a stated key, floats written with a fixed number
  of digits, JSON with `ensure_ascii=False`, sorted keys and a fixed indent. Running the analysis
  again on the same tables gives the same bytes. Each result file is written by one function.
- **A result says where it came from:** the input tables, the codification run and rules version
  they came from (columns `run` and `rules_version` of `works.csv`), and the decisions it rests
  on, in the README of its folder.
- `pathlib.Path` for every path (PTH), every file opened in a `with` and with
  `encoding="utf-8"`. Progress and diagnostics go to `logging.getLogger(__name__)`; `print` is for
  what a script reports to whoever ran it.

## Counting right

This is where an analysis goes wrong without anyone noticing, and every rule here comes from a way
it does.

- **The unit is the work**, unless the curator decided otherwise. Actions, participants,
  judgements, conflicts, scientists, practitioners and tags are nested in works, and a series has
  many more of them than a film. A count over actions is a count weighted by how much each work
  has, so every number says what it is over ("of 91 works", "of 2,060 actions in 91 works"), and
  a statistic over nested rows is first summarised per work, or uses a method that knows the rows
  are grouped, as the curator decides. The arcs of a series (`units.csv`) are counted as the
  curator decides, never by default.
- **Every percentage has its denominator**, and the works left out are counted by reason ("7
  tags-only works not rated"). A filter that drops rows returns, or logs, how many it dropped and
  why. A `continue` in a loop over works is a place to check for this.
- **Joins are checked.** Tables are joined on `imdb_id` (and `unit`), and the join asserts the
  shape it expects: one-to-one, or many-to-one with every row matched. A row lost in a join is the
  commonest silent error in an analysis; the totals before and after are compared.
- **A multi-valued field** (`groups`, `trait`, `agents`) counts a work once under each of its
  values, so the counts add up to more than the works, and the table says so.
- **Small numbers stay visible.** The pilot has about 100 works, and a split by decade or type
  leaves cells of two or three. Counts are shown beside every percentage, and no test, interval or
  p-value is reported that the curator did not ask for.
- **Randomness has a seed.** A bootstrap or a permutation draws from a generator made from a seed
  that is a parameter (`random.Random(seed)`, `numpy.random.default_rng(seed)`), never from the
  global one, and the seed is written beside the result.
- **Floats.** Compare with `math.isclose` or `pytest.approx` and a tolerance with a reason, never
  `==`. A sum runs over keys in sorted order, so that its last digits do not change between runs.
- **A statistic computed by our code is checked once against an independent one**, R or scipy or
  a hand calculation, on a small case. The values and the command that gave them go in the test.

## Errors

Errors never pass silently.

- A `try` is written only for a particular exception expected at that line, named in the
  `except`, and handled so that the failure stays visible: raised again with context
  (`raise ... from err`, B904), or turned into a record in the output with its reason. Never into
  a default value, an empty result, a skip or a `pass` (BLE001, S110, S112, SIM105). With no
  particular exception in mind there is no `try`, and the error propagates.
- `contextlib.suppress` is an `except: pass` and follows the same rule. No `dict.get(key,
  default)` where a missing key is a defect: index the dict and let it raise.
- An error in the input (a bad table, an unknown value, a missing file) raises with a message
  that names the file, the row and the value, built before the `raise` (EM, TRY003). The script
  lets it reach the top with its traceback; the curator and the next session read it.
- `assert` is for what the code itself guarantees, never for checking an input.
- Subprocesses run with a list of arguments, `check=True` (PLW1510) and a timeout.

## Types, names and defaults

- Type hints on every function (ANN), checked by ty with every rule an error. Parameters take the
  abstract type (`Iterable`, `Sequence`, `Mapping`), returns give the concrete one. No `Any`; a
  `cast` has a comment saying why it holds. Syntax of 3.12 and later: `X | None`, `def
  first[T](xs: Sequence[T]) -> T`, `type WorkId = str`.
- A closed set is a `StrEnum`, never bare strings compared in several places. A `match` on it
  ends with `case _: assert_never(value)`, so a member left out is a type error.
- No `from __future__ import annotations` (TID251): annotations are lazy on 3.14 and later.
- **A name says what the value is**, in the words of the coder sheets and `docs/theory/`: `work`,
  `unit`, `participant`, `practitioner`, `action`, `judgement`, `portrayal`; never `data`, `d`,
  `tmp`, `rec`, `n`. A count says what it counts: `n_works`, `n_actions`.
- **A function is named for what it does, with a verb**, and one verb means one thing:

  | verb | means |
  |---|---|
  | read | take a file into values, without interpreting them further |
  | parse | turn text into values of the project (enums, tuples) |
  | write | put values into a file |
  | get | return something held, or cheap to work out from it |
  | find | search for something |
  | check | test a condition and raise when it fails |
  | count | return how many of something there are |
  | summarise | reduce the rows of each work to one row per work |
  | make | build a new value or table |
  | format | turn a value into text for a person |
  | is | answer a yes-or-no question, returning a bool |
  | calc | work out a number or a matrix of numbers |
  | describe | give the values of a group, one row per value |
  | select | keep the rows a decision asks for |
  | sort | put in an order |
  | shuffle | put in a random order drawn from a seeded generator |
  | run | carry out one command of a script's command line: read, call the pure functions, write |
  | compare | set two codings of the same thing side by side and say where they differ |
  | pair | match the items of two codings one to one, keeping those left unmatched |
  | merge | join two codings and the decisions on their differences into one |

  When no verb fits, a row is added here in the same change as the code that first uses it.
- A value that changes a result (a threshold, a cut between decades, a minimum cell size) is a
  named module constant (PLR2004) with a comment saying where it comes from: "the curator,
  2026-12-20" or "guessed, not measured".
- No `bool` parameter that switches behaviour (FBT): an enum with two named members.
- Private by default (`_name`): only what another script or a test calls is public.

## Dependencies

- A runtime dependency is the curator's decision, asked with what it gives, what it costs and what
  the standard library would need instead.
- **The statistics use pandas, scipy and statsmodels** (the curator, 2026-12-20; pandas 3.1.2,
  scipy 1.18.1, statsmodels 0.15.0). pandas was chosen over polars because statsmodels is built on
  it and has the models for rows grouped in works; speed does not matter at this size. Not polars
  beside it: one table library. numpy, under all three, is declared too (the curator, 2026-12-22;
  numpy 2.5.5), so a script that imports it does not rest on pandas pulling it in. A DataFrame is
  a value like any other: a function does not change the one it receives (no `inplace=True`, no
  assignment into an argument's columns), and returns a new one. Sentinel columns are read as
  strings and parsed into the column's enum values, never left to pandas' guessing of missing
  values (`keep_default_na=False`, `dtype=str` on `read_csv`). A join uses `merge(...,
  validate=...)` with the shape it expects.
- Development tools (ruff, ty, pytest, hypothesis) are added with `uv add --dev` without asking,
  pinned to an exact version, and said in the report. A new ruff or ty release changes what the
  checks report, so raising a pin is a change of its own that fixes what the new version finds.
- uv runs everything: `uv run`, `uv add`, never `pip`, a venv activated by hand or an edit of
  `uv.lock`.

## Tests

- Tests are in `code/tests/test_<module>.py` and run with `uv run pytest`. The whole suite takes
  seconds.
- **The expected values are literals**, from a hand count, the curator's decision or an
  independent program (the command in a comment). A test never computes its expected value with
  the code under test or a copy of its rule.
- **The inputs are tiny tables built in the test**: a few CSV lines written to `tmp_path`, or
  rows built directly. Larger fixtures go in `code/tests/data/`, each with a line in its README
  saying what it holds. A unit test never reads the real `results/codings/` or `works/entries/`,
  which change; a check on the real tables is a script.
- **A test has to be able to fail.** Check the case against the usual ways it cannot: every work
  with the same portrayal, no sentinel in the column, no multi-valued row, a join where every row
  matches, a parameter always left at its default. When in doubt, break the code and see the test
  fail.
- **Malformed input gets cases of its own**: an unknown value in a closed column, a missing
  column, a duplicate key, an empty table, a work in one table and not in the other.
- One test per behaviour, named for the behaviour and its outcome
  (`test_tags_only_works_are_counted_as_not_rated`). Cases of one rule go in one
  `pytest.mark.parametrize` with `ids`. No mocks of the project's own functions or files.
- Every warning is an error in the tests (`filterwarnings = ["error"]`).

## Code written before the rules

The scripts written before 2026-12-20 follow none of the lint, type or format rules, and are
listed in `pyproject.toml` (ruff's `extend-exclude`, ty's `exclude`), so the checks cover only new
code.

- A small fix to a listed file (a bug, a new option) is made in its own style, and its tests run.
- Before a substantial change, the file leaves the list in a change of its own: `ruff format`,
  annotations, the lint and ty findings fixed, its behaviour unchanged and its tests passing. If
  it has no tests, tests of what it does come first.
- The codification scripts (`code/codify.py`, `code/codification/`) are run by coding agents. They
  are not changed while a coding run is in progress.
- Scripts that agents write in their scratch folders under `runs/` are not checked. A scratch
  script that gets reused moves to `code/` and follows these rules.

## Before the work is called done

```
uv lock --check
uv run --locked ruff format --check
uv run --locked ruff check
uv run --locked ty check
uv run --locked pytest
```

And `uv run code/validate.py` when entries changed. Report what each printed when it failed, and
pytest's counts when it passed. A lower count than before means a test was lost. pytest exits with
5 when it collected nothing, which is "not run", not a pass. A check that could not be run is
reported as not run.

## When this skill is wrong

It was written on 2026-12-20 from the coding skills of book_parser and pvc_eval, adapted to this
project. Its tooling was checked that day against ruff 0.17.8, ty 1.5.0 and pytest 9.2.0. When a
rule proves wrong or a check is missing, correct it here with what showed it.
