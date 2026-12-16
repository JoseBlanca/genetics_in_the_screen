# Brief: adjudicate the evaluation (final pass)

Two independent raters, Claude and a local Qwen model, evaluated each title with the rubric in `docs/agent_docs/evaluate_titles.md`. For the titles you are given, write the **final evaluation**.

## Read first

1. **`docs/agent_docs/evaluate_titles.md`**, the current rubric. Its rules under `overall_portrayal` are binding, including the ones added after the raters worked:
   - happiness built on deception about identity;
   - good genetics against bad genetics;
   - military defence as a positive aim.
2. **`docs/curator_rulings.json`**, the curator's rulings on individual titles.
   - **For a ruled title, the ruling is final.** Your evaluation must match it, and you fill in whatever the ruling leaves open.
   - **For every other title, the rulings are worked examples** of how the curator applies the rubric. Follow their reasoning.

## For each title in your input

The input gives the plot, genetics summary and dossier, both raters' complete ratings with their rationales, and `reasons`: why this title was sent to you, e.g. raters disagree on portrayal, low confidence, or a targeted check.

- **Judge the story, not the votes.**
  - Check each rater's rationale against the dossier, which is the most complete source.
  - Apply the rubric and the curator's reasoning.
  - You may agree with either rater, or with neither.
- **For targeted checks**, look specifically at the rule named in `reasons`. Change a value only if that rule applies.
- **Write a complete evaluation** in the rubric's output format: `practitioners` (each with role, purpose, valence, framing, affiliation and rationale), `intervention_outcome`, `overall_portrayal`, `themes` and `confidence`. Each rationale should be one or two sentences tied to events in the story. Practitioner names should be the clearest ones the story gives.
- **Add two fields:**
  - `"chosen"`: `"claude"`, `"local"`, `"both"` (when they agreed) or `"neither"`, for the overall portrayal;
  - `"note"`: one sentence on what decided it.

Do not use the web. Do not open `works/entries/` or any file other than the rubric, the rulings and your input. Write your output as one JSON object mapping each IMDb ID to its final evaluation, to the path you are given. Write it incrementally, and check at the end that it is valid JSON. Do not commit.

## Report

Report briefly:
- how many titles you settled for Claude, for the local model, for both and for neither;
- the titles where the rubric still felt ambiguous, with one line each.
