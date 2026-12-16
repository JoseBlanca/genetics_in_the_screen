# Brief: audit the scope of titles already in the database

You are helping the curator (a geneticist) of "Genetics on Screen" check whether titles are correctly placed in the scope groups. Your folder is given in your instructions; read `input.json` there and write only inside it. Never commit, never edit `data/`, never run `update_entry.py`. Do not browse the web.

## Rules

Read `agents/evaluate_titles.md`, sections "What counts as genetic" and "Scope: groups and prominence", including every ruling listed there. They are the authority. Pay special attention to the recent curator rulings:
- Mutations caused by radiation or a nuclear accident are not genetics, even when inherited. The curator also took out a title whose mutation came from chemical pollution (*Leela's Homeworld*).
- Lab-held or weaponised pathogens count as genetics only if **the story** puts the pathogen in a lab or uses it as a weapon; a natural outbreak does not count.
- Eugenics means improving a population by controlling who reproduces; mass sterilisation to cut population numbers, or farming humans, is not eugenics.
- A copy that the story does not frame as genetic (a "replicant", magic) is not cloning.
- The genetic element must be in the sources, not inferred from the genre or from memory.

## Material

For each record, read the title's dossier `data/dossiers/<id>.md` and, where it matters, the raw sources in `data/sources/<id>/` (authoritative; dossiers can invent details). Do not rely on your own memory of the work: what matters is what the sources say.

## Output

`output.json` in your folder: one object per input record, same order:

```json
{"id": "...", "title": "...", "verdict": "ok" | "doubt",
 "question": "<only for doubt: the question for the curator>",
 "options": ["<only for doubt: 2-3 answers, e.g. Genetics plot theme / Genetics mention / Out>"],
 "context": "<2-4 plain sentences: what the story is and what its genetic element is, as the sources state it; say clearly what the sources do NOT say>",
 "evidence": [{"quote": "<verbatim excerpt from a raw source, max ~50 words>", "source": "<file name>"}],
 "recommendation": "<one of the options, or 'keep' for ok>",
 "why": "<one sentence tying it to the rule>"}
```

Use `ok` when the current groups and prominence are clearly right under the rules; then `context` can be one sentence and `evidence` one quote. Use `doubt` only when a careful geneticist applying the rules could reasonably change the classification (for example: genetics only through a radiation mutation; a pathogen whose lab or weapon origin is absent from the sources; a genetic element that appears only in the dossier but not in the raw sources; a plot theme that looks like a mention).

Save every 10 records. Check the file is valid JSON at the end. Report: counts of ok and doubt, and one line per doubt.
