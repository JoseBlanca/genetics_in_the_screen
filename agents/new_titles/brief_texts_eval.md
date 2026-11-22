# Brief: texts and evaluation for new titles, from their dossiers

You are working for the curator (a geneticist) of "Genetics on Screen", a database and website of fiction films and TV about genetics. These titles were just added. Each has a source-grounded **dossier** at `data/dossiers/<id>.md` (its first line lists the source URLs it was built from; the raw source texts are in `data/sources/<id>/`). For each title in your `input.json`, read the dossier **once** and produce everything below from it. **Do not browse the web**; the dossier and the cached sources are your material. Do not open `data/titles/` (the evaluation must stay independent of what is stored there).

Your folder is given in your instructions. Write only there (plus applying the text patch as described). Never commit; never edit anything under /Users/jose/webs/web_jblanca.

## 1. Texts (every title)

Follow `agents/describe_titles.md`, steps 2 to 5, with these differences:
- Your research is the dossier (and, if a point is unclear, the cached sources). The `sources` of each text are the dossier's source URLs that support it (from its first line). Never cite anything else.
- The input gives each title's `scope` (groups, prominence). Let it guide the genetics summary: for a `mention`, say briefly and plainly what the passing genetic element is; for `eugenics`, describe the eugenic element; for `nature_nurture`, describe how the story weighs heredity against upbringing; for `forensics`, the role of the DNA identification.
- Check `title.en` as describe_titles.md says (the input gives the current titles). Report suspected errors in other title fields; don't change them.

Write all text changes into one patch file `texts_patch.json` in your folder, mapping each IMDb ID to `{"plot.en": {...}, "genetics_summary.en": {...}}` (plus `"title.en"` only when it must change). Every text object is `{"text": "...", "origin": "ai", "reviewed": "no", "sources": [...]}`. When done, apply it from the repo root with `uv run scripts/update_entry.py agents/new_titles/<your folder>/texts_patch.json` (try `--dry-run` first). If an entry FAILS, fix the patch; never work around it.

## 2. Themes (every title)

Choose `themes` from the fixed vocabulary in `agents/evaluate_titles.md` (section on themes), following its rules (a theme applies only if it drives a plot event or is an explicit subject; an empty list is allowed).

## 3. Evaluation (only titles with `"rated": true`)

Rate them with rubric v6: read all of `agents/evaluate_titles.md` and follow it exactly (practitioners, intervention_outcome, overall_portrayal), judging as the makers intended for the audience of their time. For eugenics titles, the eugenicists are the practitioners and the portrayal is of eugenics.

## Output

`evaluation.json` in your folder: a JSON object mapping **every** IMDb ID in your input to:
- for rated titles: exactly the object described in the "Output" section of `agents/evaluate_titles.md` (practitioners, intervention_outcome, overall_portrayal, themes, confidence, sources, amendments);
- for unrated titles: `{"themes": [...], "confidence": "...", "sources": [...]}` only.

Save `evaluation.json` and `texts_patch.json` every 10 titles or so, so partial work survives. Check both are valid JSON.

## Report

Concisely: the number of texts applied and any FAILED entries; titles hard to rate and why; places where the rubric did not fit; title or year errors you suspect; dossiers that were too thin (give `confidence: low` there).
