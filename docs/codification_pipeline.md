# The codification pipeline (draft, 2026-12-18)

How every work in the database is coded, from the scope check to the derived values. Built from the
100-work trial (`runs/archive/codification_trial100/`, findings in its `report.md`). Rules and
rulings live elsewhere: the coder sheets in `docs/agent_docs/sheets/`, the scope rules in
`docs/agent_docs/evaluate_titles.md`, the curator's decisions in `docs/rulings.md` and the trial's
`compare/clarification_decisions.md`. This document says who does what, in what order, and where the
results go.

Status: draft. Items marked **to build** do not exist yet.

## Overview

| Step | Who | Reads | Writes | Check before the next step |
|---|---|---|---|---|
| 0. Scope check | 1 agent per batch | entry scope, dossier, dialogue | `scope.json` | curator reviews every change and doubt |
| 1. Dossier enrichment | 1 agent (Sonnet; Opus for series) | dossier, sources, dialogue | `<id>.enrichment.md`, episode dossiers | thin dossiers flagged |
| 2. Facts | 1 Opus coder | dossier, enrichment, sheets | `facts.json` | fact validator |
| 3. Conflicts | 2 Opus analysts, 1 Opus adjudicator | facts, dossier, sheets | `conflicts.json` | validator |
| 4. Judgements | 2 Opus analysts, 1 Opus adjudicator | facts, conflicts, dossier, sheets | `judgements.json` | validator |
| 5. Tags | 1 tagger; adjudicator for flagged cases | dossier, facts, conflicts, tag sheet | `tags.json` | rule flags settled |
| 6. Derivation | script | facts, conflicts, judgements | `derived.json` | derivation check: errors go to a reviser |
| 7. Curator spot-check | curator | plain summaries | verdicts | corrections applied, rule problems batched |

Batches of 5 works per agent (10 for tags); a long series is a batch of its own.

## Step 0: scope check (first, before any coding)

The trial found that 2 works in 100 were out of scope, 1 was in the wrong group, and 8 were in scope
only as nature versus nurture. Coding those works was wasted or wrong, so scope is checked first.

An agent reads each work's entry scope, dossier and dialogue and answers:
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

The agent proposes; the curator rules on every proposed change and every doubt, in the usual
review: one work at a time, plot context, plain language. Rulings are applied to the entries through
`code/update_entry.py`.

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
- **Tags**: a tagger decides each tag; the tag rules only flag cases for a second look, and an
  adjudicator settles the cases where tagger and rule differ (decision 30). Rule-made tags were
  unreliable (α 0.18–0.45).

Blindness: coders read only their sheets, the dossiers and their inputs: never `works/entries/`,
`source_data/`, `docs/theory/`, `docs/rulings.md`, the other sheet, other agents' folders, or the
web. Commit subjects name no work and no ruling while coders run.

## Step 6: derivation

A script turns the judgements into the work's values: overall portrayal (by storyline in a series),
the outcome of genetic interventions, the practitioners, the science valence. Its check reports
judgements that do not follow the carry-over tables; each such error goes to a reviser, who fixes the
coding (the trial's last nine were fixed this way).

## Step 7: the curator spot-check

About one work in ten, drawn at random, plus every positive work and any low-confidence reading. A
writer agent turns the coding into a plain summary (plot, what the work says about the genetics, the
verdicts with reasons); the curator reads it and says right or wrong. In the trial this found what
the agreement figures could not: errors every coder shared because they read a rule the same wrong
way (ordinary medicine counted as genetics; a DNA test that settles a mystery read as positive;
nature versus nurture given a portrayal).

## Rule changes during a run

- The sheets are frozen for the run. A new problem is written to a pending list, not fixed in place.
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
  scope.json        step 0: groups, prominence, stance, doubts and rulings
  facts.json
  conflicts.json
  judgements.json
  tags.json
  derived.json      the script's output
  meta.json         rules version (git commit of the sheets), date, agents and models per step,
                    curator corrections, confidence
```

The JSON files are the only source. Tables (pandas data frames, a DuckDB or SQLite file) are built
from them by a script and can be rebuilt at any time; they are never edited. Agents' working output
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

## To build before the full run

1. The scope-check prompt and its review page (step 0).
2. One production driver: `code/run_passes.py` already plans, renders, checks and gates steps 1–5;
   it needs the tag adjudication, the derivation and its error loop, and the copy of settled files to
   `works/codings/`. The derivation scripts move from `runs/codification/trials/judgements/` to
   `code/`.
3. The writer of `works/codings/` and the script that builds tables from it.
4. A cost estimate from the trial's usage, per work and per step.
5. Curator decisions pending: the rule on tests (a genetic test is judged by what the work does with
   it, not as positive because it settles a question) to add to the sheets. The relevance field in the
   entry schema (approved; to add with the scope check).
