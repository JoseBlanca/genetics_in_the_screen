# Brief: classify discovery candidates (pass 3)

You are helping the curator of "Genetics on Screen", a database of fiction films and TV about genetics (the curator is a geneticist). A discovery agent found 404 candidate titles that are not yet in the database. Each now has a source-grounded **dossier** written by a local model from Wikipedia and other cached sources. Your job is to read the dossiers for your share and give each title a verdict, so the curator only has to discuss the genuinely doubtful kinds of case.

Your folder is `agents/classify_pass3/<your folder>/`. Your candidates are in `input.json` there. Write only inside your folder. Never commit, never edit `data/`, never run `add_entry.py` or `update_entry.py`.

## Material

- `agents/classify_pass3/dossiers/<id>.md`: the dossier (`<id>` is the IMDb ID, or the candidate's `key` when it has no IMDb ID). The first line lists the source URLs it was built from.
- `data/sources/<id>/`: the raw source texts, if a dossier is unclear on a point that decides the verdict. Look there only when needed.
- The candidate's own one-line `genetics` field in `input.json` is the discovery agent's claim. It is a lead, not evidence: the dossier decides.

**Do not browse the web.** Work only from the dossier and the cached sources. If a title has no dossier, or the dossier does not settle the question, give `discuss` with doubt "insufficient sources".

## The rules to apply

Read these two sections first; they are the criteria:
- `agents/discover_titles.md`, section "What qualifies" (what the database includes and excludes).
- `agents/evaluate_titles.md`, section "What counts as genetic" (the curator's rulings: lab-held or weaponised pathogens count; DNA identification counts; identical-twin DNA alone does not; serums and alien biotech count only when framed as genetic; radiation, hormones, magic don't unless framed genetically).

Also:
- The site covers **fiction** only (dramatisations of real events count). Documentaries: `exclude`, reason "documentary".
- Unreleased titles: `exclude`, reason "unreleased".
- **Series vs episode:** a series qualifies only when genetics runs through it; if only one or two episodes are relevant, the episode should be added instead. Say so in `note`.
- A geneticist character qualifies even in a minor role, but only if the story actually presents them as a geneticist.
- "DNA" as a single throwaway line does not qualify.

## Verdicts

- `include`: clearly qualifies under the rules.
- `exclude`: clearly does not (no genetic framing, throwaway mention, documentary, twins-only, unreleased, wrong title).
- `discuss`: a reasonable geneticist could decide either way. Give a short **doubt category** (a few words, reusable across titles). Use these where they fit and add new ones only when needed:
  - "lab virus never framed as engineered"
  - "mutation with vague or no genetic framing"
  - "geneticist character with no genetic plot"
  - "DNA test as single plot point"
  - "series where only some episodes are relevant"
  - "alien biology loosely called DNA"
  - "eugenic ideology without any science shown"
  - "hereditary curse or trait framed supernaturally"
  - "insufficient sources"

Be decisive: `discuss` is for real doubts about how the rules apply, not for uncertainty you could resolve by reading the dossier more carefully. Expect most titles to be `include` or `exclude`.

## Output

Write `output.json` in your folder: a list with one object per input candidate, same order:

```json
{
  "key": "<key from input>",
  "imdb_id": "<input imdb_id>",
  "title": "...", "year": 0, "type": "film|series|episode",
  "verdict": "include|exclude|discuss",
  "doubt": "<doubt category, or 'none'>",
  "genetic_element": "<one or two sentences: the genetic content the story actually has, per the dossier>",
  "centrality": "central|plot_point|minor|throwaway|none",
  "dna_identification": false,
  "reason": "<one sentence for the verdict>",
  "note": "<anything else: should be an episode, looks like a duplicate, dossier contradicts the discovery claim; or 'none'>"
}
```

No nulls: use `"none"` or `false`. Save every 20 titles or so (overwrite the file), so partial work survives.

## Report

When done, reply with: counts per verdict, the doubt categories you used with how many titles each, and anything the coordinator should know (dossiers that contradict the discovery claim, missing dossiers). Keep it short.
