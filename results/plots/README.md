# Plot moves and plot groups

Analysis only: nothing here goes into the coding, the coder sheets or the prompts (the curator,
2026-12-20).

## What is here

| file | written by | what |
|---|---|---|
| `story_moves.csv` | `code/plot_marks.py` | each story's mark (yes, no, unsure) for each of the 24 plot moves, and the reading that gave it |
| `story_order.csv` | `code/plot_marks.py` | each story's "yes" moves in the order they first happen |
| `left_out.csv` | `code/plot_marks.py` | the stories left out, and why |
| `groups/` | `code/plot_groups.py --n-groups 4` | the grouping of the stories by their moves |
| `kinds_by_plot.csv`, `kinds_by_plot.svg` | `code/analysis/kinds_by_plot.py` | the kinds of main scientist (ruthless, caring, haunted) in each plot group; one vote per person, shared among their grouped storylines |
| `moves.csv`, `move_counts.csv` | `code/analysis/plot_moves.py` | the moves found by rules in the coded facts: a cross-check only |
| `plot_moves.md` | by hand | draft 1 of the list of moves, for the curator; out of date |

## How the marks were made

- A **story** is a film, an episode, or one storyline of a series, from the works coded in full in
  the trial codification (works coded for tags only are not read; 7 such stories). Stories with fewer
  than 5 coded actions are left out (13; the curator, 2026-12-20): the cut was made by
  `code/analysis/plot_moves.py` (`select_stories`, `MIN_ACTIONS`) when the stories were handed to the
  readers (`runs/plots/reading/batches.py`, `runs/plots/recheck/stories.json`, 124 stories), so these 13
  are not in `left_out.csv`. Four more whose sources are too thin to judge are (`left_out.csv`): 120
  stories in 86 works remain.
- The moves are defined in `runs/plots/reading/definitions.md`. Rules on the coded facts found only
  half of the moves readers found (hand check, `runs/plots/hand_check/`), so the moves were marked by
  reading agents from each story's dossiers, sources and dialogue. On 15 stories read twice blind,
  the two readings gave the same mark in 317 of 345 cases and opposite ones (yes and no) in 3.
- The curator then ruled (2026-12-20): beings born genetically different are never creations, and have
  their own move, `persecuted_for_genes`, which also covers natural creatures held for their genes but
  not being condemned for one's sex; beings changed by accident through any human action, and those that
  inherit a change people made in a parent, are creations. The moves these rulings change were read
  again: moves 12, 13, 23 and 24 in every story (`runs/plots/recheck/`, `accidental/`, `inherited/`),
  then all nine moves that depend on what counts as a creation (7, 8, 10 to 13, 21 to 23) in the 27
  stories with accidental or inherited creations (`runs/plots/creation_moves/`; 29 marks changed), and
  last the curator's own marks (`overrides.json`). The order of the layers is in `code/plot_marks.py`.
- "A hidden truth comes out" (`truth_out`) is in 86% of the stories and stays in (the curator,
  2026-12-20): it tells little apart, but it is a trait of these stories.

## How the stories are grouped

- Two stories are as far apart as one minus the "yes" moves both have over the "yes" moves either has
  (Jaccard), over the moves marked yes or no in both; a move marked unsure is not compared.
- Hierarchical grouping with **Ward's linkage**. The mean linkage used for the practitioners puts most
  stories in one mass and the rest in pairs. Ward's linkage on a Jaccard distance is common practice but
  not exact (Ward assumes Euclidean distances). Chosen by the curator, 2026-12-20.
- Ties make the tree depend on the order of the stories; the grouping kept is the most common over
  1,000 random orders. For four groups it is 37% of them (`order_share` in `stability.csv`); the others
  differ in a few stories at the edges.
- Stability: the mean best Jaccard similarity of each group over 1,000 draws of the works with
  replacement, the storylines of a series drawn together (Hennig 2007; above 0.75 a group is usually
  taken as real, below 0.6 as dissolving).
- Four groups (the curator, 2026-12-20), seen in `stability.csv`. With three,
  every group comes back above 0.6, but the breeding stories and the bad-blood stories join into one
  group of 35 with no move of its own; with four they are apart, and the breeding group comes back at
  0.58. Five or more split only the largest group, into parts that come back less.
- Checks: `chance.csv` compares the stability with that of 100 tables whose moves were shuffled among
  the stories, each move as common as before (`shuffled_n_stories` is the median size of the shuffled
  group of the same rank); `without_long_series.csv` groups again without the
  works with 4 or more storylines, and counts the stories that stay together.
- The place of a move (`place` in `group_moves.csv`) is its mean relative rank in the stories of the
  group that have it, 0 first and 1 last, 0.5 when it is a story's only move. `share` counts an unsure
  mark as not yes. In `members.csv` a story's distance to its own group leaves itself out.
- Seed 20261223. The marks come from agents reading the texts; no person has checked them.

## The four plots (the curator's names, 2026-12-20)

In `groups/members.csv` and `group_moves.csv` the groups are numbered from the largest:

1. **The creature** (75 stories): a being is made or altered, often against a warning; it is held and
   used, gets loose and harms; the truth comes out; it turns on its maker, and dies or ends free.
2. **Breeding people** (19): beings are made, or someone plans who is born; the truth comes out.
   The least stable group (0.58).
3. **Bad blood** (16): someone born different, or thought to carry bad heredity, is persecuted; the
   story asks whether character comes from the genes; they learn their origin.
4. **The germ** (10): a germ is made and gets loose, a cure is sought, the maker falls.

## The rules as a check on the readers

`code/analysis/plot_moves.py` finds the moves in the coded facts, with no agent reading the story. After the
trial codings were revised (plan before batch 2, step 2) its rules were rewritten (2026-12-20), tuned on half
of the works and scored on the other half (`runs/codification/revision_b2/score_plot_rules.py`):

| on the half not used for tuning (65 stories) | found of the readers' "yes" | right when found |
|---|---|---|
| old rules, revised codings | 58% | 90% |
| new rules, before the code review | 69% | 90% |
| after the code review | 70% | 91% |

The reviewers saw the marks of both halves, so the middle row is the clean score. On all 120 stories: 73% and 92%.

- Placing each story in the plot whose stories it is nearest to on average, its own work left out
  (`runs/codification/revision_b2/place_by_rules.py`), the rules' moves give the readers' plot for 94 of 120
  stories; the readers' own moves give it for 109. Of the 26 others, 12 are creature stories placed with the
  germ. The 120 include the works used for tuning.
- So the rules stay a cross-check: the groups use the readers' marks. Still often missed: the project
  destroyed (about half; the sheet asks for it as its own act, `halt`, and coders often leave it out), the
  creation dies, the creation ends free, and character on trial.
- Looser than the definitions: any knowledge found or told counts as `truth_out`, since the hiding is often not
  coded (103 of the 120 stories have the move, so it tells little); healing a creation by any means counts as
  `cure_sought`. An idea on trial that no action names counts from the first action of the work.
- In `moves.csv`, `place` is the action's place in the story and `order` its number in the coding.
