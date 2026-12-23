# The codification pipeline (draft, 2026-12-18)

How every work in the database is coded, from the scope check to the derived values. Built from the
100-work trial (`runs/archive/codification_trial100/`, findings in its `report.md`). Rules and
rulings live elsewhere: the coder sheets in `docs/agent_docs/sheets/`, the scope rules in
`docs/agent_docs/evaluate_titles.md`, the curator's decisions in `docs/rulings.md` and the trial's
`compare/clarification_decisions.md`. This document says who does what, in what order, and where the
results go.

Status: built, not yet run on new works (2026-12-18). Driver `code/codify.py` (its docstring lists
the commands); prompt templates `docs/agent_docs/prompts/`; derivation and tag scripts
`code/codification/`; tables `code/codings_tables.py`.

## Overview

| Step | Who | Reads | Writes | Check before the next step |
|---|---|---|---|---|
| 0. Scope check | 2 Opus agents, blind | dossier, dialogue | `scope.json` | the script compares; the curator rules on every difference |
| 1. Dossier enrichment | 1 agent (Sonnet; Opus for series) | dossier, sources, dialogue | `<id>.enrichment.md`, episode dossiers | thin dossiers flagged |
| 1b. Storyline split (series only) | 2 Opus splitters, blind; 1 Opus adjudicator where they differ | enrichment's table "The genetic stories", dossiers, facts sheet §2 | `<id>.storylines.json` | `codify.py split-compare` |
| 2. Facts | 1 Opus coder | dossier, enrichment, sheets | `facts.json` | fact validator |
| 3. Conflicts | 2 Opus analysts, 1 Opus adjudicator | facts, dossier, sheets | `conflicts.json` | validator |
| 4. Judgements | 2 Opus analysts, 1 Opus adjudicator | facts, conflicts, dossier, sheets | `judgements.json` | validator |
| 5. Tags | 1 Sonnet tagger; Opus adjudicator for flagged tags | dossier (tagger); facts too (adjudicator) | `tags.json` | rule flags settled |
| 5b. Practitioners | 2 Opus coders, 1 Opus adjudicator | the people listed from facts and judgements; enrichment, dossier | `practitioners.json` | `code/practitioners.py check` |
| 5c. Warnings | 2 Opus coders, 1 Opus adjudicator of the cases they differ on | facts, dossier, enrichment | `warnings.json` | `code/warning_coding.py check`, `codify.py warnings-merge` |
| 6. Derivation | script | facts, conflicts, judgements | `derived.json` | derivation check: errors go to a reviser |
| 7. Curator spot-check | curator | plain summaries | verdicts | corrections applied, rule problems batched |

Batches of 5 works per agent (10 for tags); a long series is a batch of its own.

The driver is `code/codify.py`; it runs every step above (added 2026-12-21 for batch 2: the split,
practitioners and warnings steps, and the double-coded works). Works marked `double_coded` in the
run's `works.json` get a second, independent facts coder and a second tagger, to measure agreement
against the trial (curator, 2026-12-21); only the first feeds the later steps. The other double
steps already have two coders on every work.

## Step 1b: the storyline split (series only)

Decided by the curator (2026-12-21; `runs/codification/pending_problems.md`, "Storylines"). After
enrichment, two agents split each series into storylines blind (prompt `split.md`; rules of the
facts sheet §2), each writing `<id>.storylines.json` (format: `code/storylines.py`). `codify.py
split-compare` compares them: the same basis and the same episodes grouped into storylines of the
same kinds is agreement, and the first splitter's split is settled; otherwise an independent agent
(prompt `split_adjudicator.md`), not the curator, settles it. Every later prompt (facts, conflicts,
judgements, practitioners, warnings, reviser) lists the settled storylines, and the facts coder uses
them as the units. Films and episodes are one storyline each and are not split.

## Step 0: scope check (first, before any coding)

The trial found that 2 works in 100 were out of scope, 1 was in the wrong group, and 8 were in scope
only as nature versus nurture. Coding those works was wasted or wrong, so scope is checked first.

Two agents (`docs/agent_docs/scope_check.md`, prompt `scope.md`) read each work's dossier and
dialogue, blind to the entry and to each other, and answer:
- **In scope at all?** Some genetic science or technology, eugenics, or nature versus nurture as a
  main topic (the groups and their tests are in `evaluate_titles.md`). A story about who counts as
  family (a swapped baby, biological against social parents) is not nature versus nurture unless it
  asks what makes the person (decision 32). Schoolbook facts (chromosomes decide sex) are not
  genetics.
- **Which groups**, and the nature-versus-nurture stance (nature, nurture, both).
- **How relevant the genetics is to the plot** (genetic science or eugenics), on three levels
  (curator, 2026-12-18; `evaluate_titles.md`, "Relevance"; for a series also per storyline):
  - *central*: the story is about it; without it there is no story;
  - *relevant*: a storyline, a recurring element or a turning point; without it part of the plot
    changes;
  - *mention*: a line, a scene or a background detail; without it the plot stands.
  The present `prominence` field maps onto it (plot theme = central or relevant). Two agents set it
  blind; their differences go to the curator with the scenes.
- **Doubts**, with the scenes that raise them.

`codify.py scope-compare` settles a work when both agents agree with each other and with the
entry's groups and stance (and the entry's prominence does not contradict their relevance); every
other work goes to `<run>/scope/questions.md`, with both answers, their reasons, evidence and doubts.
The curator rules on those in the usual review (one work at a time, plot context, plain language);
the rulings go in `<run>/scope/rulings.json` (`{id: {groups, relevance, nature_nurture, storylines, note, decided_by}}`, `decided_by` being
`curator`, or `session` for the ones the curator delegates), and
`scope-settle` writes the settled scope to `<run>/scope/settled/` and to the entry (through
`update_entry`, with the relevance; a scope the curator ruled as curator-reviewed, one the session decided not). The entry's `scope.relevance`
is optional until every entry has been through the scope check, so that the discovery runs, which
write whole scopes, keep working.

What follows from scope:

| Scope | What is coded |
|---|---|
| no group | nothing; the entry stays, unpublished |
| nature versus nurture only (with or without forensics) | no portrayal of genetics (decision 32); the stance is the entry's scope; tags only |
| genetics (any relevance), or eugenics | the full pipeline, steps 1–7 (curator, 2026-12-18: mentions too) |

## Steps 1–5: coding

As in the trial, with the frozen sheet B:
- **Enrichment** (`docs/agent_docs/enrich_dossiers.md`): checks the dossier against its sources and
  the dialogue, adds missing scenes, and for a series whose premise is genetic writes a dossier for
  every episode. A dossier resting on one thin source is flagged; its work is coded but its reading is
  marked low confidence (*Terminus*, *The Escape* in the trial).
- **Facts**: one Opus coder. Two coders were tried; one Opus coder was enough once the later passes
  were double.
- **Conflicts and judgements**: two analysts code blind, an adjudicator settles their differences
  with the dossier in hand. Agreement in the trial: portrayal 94% (α 0.89), conflicts α 0.86.
- **Practitioners** (added 2026-12-20; sheet `sheets/practitioners/`, prompts `practitioners.md` and
  `practitioners_adjudicate.md`): how the work presents each person who does genetic work, among
  them the portrayal traits that left the facts sheet. `code/practitioners.py list` gives each
  work's people for the prompt, `check` checks a file, `agree` writes the coders' disagreements for
  the adjudicator.
- **Warnings** (added 2026-12-20; sheet `sheets/warnings/`, prompts `warnings.md` and
  `warnings_adjudicate.md`): the dangers the work attaches to genetics, as warnings of a closed list
  of 28 or `other`. `code/warning_coding.py` has the same three commands. The adjudicator decides
  only the cases the coders differ on (`cases.md`, written by the driver), in a `decisions.json`;
  `codify.py warnings-merge` (`code/warning_adjudication.py`) merges them with what the coders agree
  on. The practitioners and warnings coders read the settled facts and judgements from
  `<run>/codings/<id>/`, copied there by the driver.
- **Tags**: a tagger decides each tag; the tag rules only flag cases for a second look, and an
  adjudicator settles the cases where tagger and rule differ (decision 30). Rule-made tags were
  unreliable (α 0.18–0.45).

Blindness: coders read only their sheets, the dossiers and their inputs: never `works/entries/`,
`works/codings/`, `source_data/`, `docs/theory/`, `docs/rulings.md`, the other sheet, other agents' folders, or the
web. Commit subjects name no work and no ruling while coders run.

## Step 6: derivation

`codify.py derive` turns the judgements into the work's values: overall portrayal (by storyline in a series),
the outcome of genetic interventions, the practitioners, the science valence. Its check reports
judgements that do not follow the carry-over tables; each such error goes to a reviser, who fixes the
coding (the trial's last nine were fixed this way): `render --stage revise`, one round per call,
until `derive` reports none. `settle` then copies the settled files to `works/codings/`.

## Step 7: the curator spot-check

About one work in ten, drawn at random, plus every positive work and any low-confidence reading. A
writer agent turns the coding into a plain summary (plot, what the work says about the genetics, the
verdicts with reasons); the curator reads it and says right or wrong. In the trial this found what
the agreement figures could not: errors every coder shared because they read a rule the same wrong
way (ordinary medicine counted as genetics; a DNA test that settles a mystery read as positive;
nature versus nurture given a portrayal).

## Rule changes during a run

- The sheets are frozen for the run. A new problem is written to the pending list,
  `runs/codification/pending_problems.md`, not fixed in place. That file is the one place for rule
  changes waiting: every item in it is applied before the next batch starts.
- Problems are batched and brought to the curator under the triage rule: only recurring problems
  that change values, numbered, each with a recommendation and plot context.
- An approved change is written into the sheets, and revisers bring the already-settled codings into
  line with it (one reviser per batch, changing only what the rule requires).
- Every stored coding records the rules version it was coded under (below), so a later change shows
  which works need revising.

## Where results are stored

The entries (`works/entries/`) are not changed by coding, except scope rulings from step 0 and, later,
the values the site shows. Each work's settled coding is stored as JSON files, one per step:

```
works/codings/<imdb_id>/
  scope.json        step 0: groups, relevance, stance, storylines, and whether agreed or ruled
  facts.json
  conflicts.json
  judgements.json
  tags.json
  practitioners.json, warnings.json   steps 5b and 5c (from the batch after the trial)
  storylines.json   step 1b, series only (from batch 2)
  derived.json      the script's output
  meta.json         run, rules version (last commit of the sheets and scripts), date, track,
                    source files, agents and models per step, curator notes, confidence
```

A nature-versus-nurture-only work has only `scope.json`, `tags.json` and `meta.json`. The JSON
files are the only source. `code/codings_tables.py` builds CSV tables from them in
`results/codings/` (works, units, storylines, actions, participants, conflicts, judgements,
scientists, practitioners, warnings, tags), to load as data frames; they can be rebuilt at any time and are
never edited. The trial's 98 in-scope works are already there (`runs/archive/codification_trial100/
to_codings.py`; relevance `not_checked`, the curator's notes in `meta.json`). Agents' working output
stays in `runs/<run>/` until it is settled, and only settled files are copied to `works/codings/`.

## Checks of validity

- **Fresh check of the frozen pipeline:** 10–20 new works coded straight through, with no revisions;
  the curator reads plain summaries as in the trial. This measures accuracy after decisions 31 and 32
  and tests the production driver. To run before the full database.
- **The older evaluation:** the database's single-agent ratings (rubric v6) agree with the trial on
  34 of 38 works. Over the full database, every disagreement between the two methods is a cheap
  pointer to an error in one of them; a sample goes to the curator.
- **Scholarship:** for the few dozen famous works that books on genetics in film discuss (*Gattaca*,
  *Jurassic Park*, *The Boys from Brazil*, cloning films), compare our reading with the scholars'.
  Film critics rarely judge the portrayal of genetics, so reviews are not used for this.

## Left before the full run

1. A cost estimate from the trial's usage, per work and per step.
2. The analyses of the trial's codings the curator asked for (2026-12-18), which may add
   requirements.
3. The fresh check: 10–20 new works straight through the driver.
4. The relevance field becomes required in the entry schema once every entry has been through the
   scope check.
