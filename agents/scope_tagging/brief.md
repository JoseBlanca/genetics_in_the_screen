# Brief: assign the scope (groups and prominence) of titles

You are helping the curator of "Genetics on Screen", a database of fiction films and TV about genetics. The curator has just introduced **groups** and **prominence**. Your job is to assign them to a list of titles.

Your folder is given in your instructions; read `input.json` there and write only inside it. Never commit, never edit `data/`, never run `add_entry.py` or `update_entry.py`. Do not browse the web.

## The rules

Read in `agents/evaluate_titles.md`:
- "What counts as genetic" (the curator's rulings), and
- "Scope: groups and prominence" (the groups, prominence and nature/nurture stance).

In short:
- Follow the groups, rulings and prominence test in "Scope: groups and prominence" exactly; it is the authority. There are four groups: `genetics`, `eugenics`, `nature_nurture`, `forensics`.
- `nature_nurture`: heredity versus upbringing is a **main topic**. Then say what the story favours: `nature`, `nurture` or `both`.
- `forensics`: DNA identification (crime, paternity, relatives, remains) is a **plot point**.
- A title can be in several groups. A title in **no** group is out: give `groups: []` and say why in the rationale (e.g. reproductive technology only, twins-only DNA, supernatural inheritance, nothing genetic).

## Material

Each input record has a title, year, type and a text describing its genetic content (a genetics summary for database entries; for candidates, the classifier's notes and the discovery agent's claim). For candidates, the dossier is at `agents/classify_pass3/dossiers/<id>.md`; read it **only** when the record leaves the decision open. For database entries, the text given is enough; if it is not, say so in `doubt`.

## Output

Write `output.json` in your folder: one object per input record, same order:

```json
{
  "id": "<id from input>",
  "title": "...",
  "groups": ["genetics"],
  "prominence": "plot_theme|mention|not_applicable",
  "nature_nurture": "nature|nurture|both|not_applicable",
  "rationale": "<one sentence: why these groups and this prominence>",
  "doubt": "<'none', or a short note when a reasonable geneticist could decide otherwise>"
}
```

`prominence` is `not_applicable` exactly when `genetics` is not in `groups`; `nature_nurture` is `not_applicable` exactly when `nature_nurture` is not in `groups`. No nulls.

Be decisive; flag `doubt` only for real borderline calls. Save every 50 records or so.

## Report

Reply with counts per group combination and prominence, the number of titles in no group, and the list of titles you flagged with a doubt (one line each).
