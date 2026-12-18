# Where things moved (2026-12-16)

The project was reorganised. Live files (scripts, sheets, prompts, theory documents, CLAUDE.md,
HANDOFF) now use the new paths; historical reports, rulings and old run folders keep the old ones.
Read an old path through this table.

| Old | New |
|---|---|
| `data/titles/` | `works/entries/` (the curator's ratings: coders never open it) |
| `data/dossiers/`, `data/images/`, `data/sources/`, `data/schema/`, `data/README.md` | `works/dossiers/`, `works/images/`, `works/sources/`, `works/schema/`, `works/README.md` |
| `data/cache/` | `cache/` |
| `scripts/` | `code/` |
| `site_src/` | `site/` |
| `agents/codification/0_scope.md` … `4_analysis.md`, `goods_and_human_nature.md`, `layers_design.md`, `pipeline_spec.md`, `trial_plan.md`, `tags_review.md` | `docs/theory/` |
| `agents/codification/tension_review/joint/6_tensions_and_violations.md` | `docs/theory/6_tensions_and_violations.md` |
| `docs/methodology_story_analysis.md` | `docs/theory/methodology_story_analysis.md` |
| `agents/codification/pilot/rulings.md` (in the codification documents: `pilot/rulings.md`) | `docs/rulings.md` |
| `agents/curator_rulings.json` | `docs/curator_rulings.json` |
| `agents/codification/sheets/` (also `sheets/`) | `docs/agent_docs/sheets/` |
| `agents/evaluate_titles.md`, `describe_titles.md`, `discover_titles.md`, `adjudicate_evaluations.md`, `adjudicate_v6.md` | `docs/agent_docs/` |
| `agents/codification/trials/` (also `trials/`) | `runs/codification/trials/` |
| `agents/codification/trials/dossier_tasks.md` | `docs/dossier_tasks.md` |
| everything else in `agents/codification/` (`pilot/`, `study/`, `tension_review/`, `proposal_*`, `prototype_test/`, `round2/`, `review/`, `judgements_rewrite/`, `5_prototypes.md`, `6_tensions.md`, `atom_ideas.md`, `brief.md`, `codification_draft3.md`) | `runs/archive/codification/` |
| `agents/subtitles/`, `agents/subtitle_discovery/` | `runs/subtitles/`, `runs/subtitle_discovery/` |
| every other folder or file in `agents/` (`eval_*`, `posters_v*`, `new_titles*`, `scope_*`, `work_sets`, `facets`, …) | `runs/archive/` |
| `review/` (ignored) | `runs/archive/review/` |

The trial scripts stay with their trials (`runs/codification/trials/`, same depth as before). The
one-off scripts of `runs/codification/trials/round0/` and of the archive still point to the old
layout; they are kept as records.
| `runs/codification/trial100/` (moved 2026-12-18, trial closed) | `runs/archive/codification_trial100/` |
| `runs/codification/trials/judgements/derive_common.py`, `derive_B.py`; `runs/codification/trials/tags/derive_tags.py`, `compare_tags.py` (moved 2026-12-18) | `code/codification/derive_common.py`, `derive_portrayal.py`, `derive_tags.py`, `compare_tags.py` |
| `runs/codification/trials/tags/tag_list.json`, `coder_format.md` | `docs/agent_docs/sheets/B/tag_list.json`, `tags_format.md` |
