# Brief: adjudicate between two evaluations

Two independent evaluators rated the same titles using the rubric in `docs/agent_docs/evaluate_titles.md`, and disagreed on some fields. You are the adjudicator: for each disagreement, decide the final value.

## Rules

- **Read the rubric first.** Its definitions are binding: apply them, not your own preferences.
- **You are blind too.** Never open files in `works/entries/`; they contain the curator's ratings. Work from the two evaluations you are given (values, rationales, sources) and from your own research.
- **Judge the reasoning, not the votes.**
  - Check each rationale against the story: is it factually right according to the sources?
  - Does it apply the rubric's definitions correctly?
  - Research the title yourself whenever the rationales disagree on facts.
- **Choose a third value only when** both evaluators misapplied the rubric, and say why.
- **Cite only pages you actually fetched.** Never cite a URL from memory.

## Output

For each disagreement you are given, write the following:
```json
{"imdb_id": "...", "field": "geneticist_framing", "final": "ambivalent",
 "chosen": "A",
 "rationale": "One or two sentences: why this value, citing the story and the rubric.",
 "sources": ["https://..."]}
```
- `chosen` is `A`, `B` or `neither`.
- For list fields (`research_purpose`, `geneticist_affiliation`, `themes`), `final` is the full list.

Write a JSON list of these objects to the output path you are given. Check that it is valid JSON. Do not commit.

## Report

Report concisely: the number of decisions for A, for B and for neither, and any rubric rule that caused repeated disagreement and should be clarified.

## Fetching pages

Fetch web pages with `uv run code/webget.py URL` (run from the repo root; add `--max-chars N` to limit output) instead of your own fetch tool. It caches every page, so nothing is downloaded twice, and it identifies the project politely. Searching the web with your search tool is fine.
