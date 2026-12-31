# Warnings format (draft 3, 2026-12-21)

One file per work, `<imdb_id>.warnings.json`, valid JSON, no `null`:

```
{
  "imdb_id": "tt…",
  "coder": "<agent label>",
  "entries": [
    {
      "warning": "A3",
      "other_warning": "not_applicable",
      "field": ["genetic"],              // the driving field or fields it is attached to
      "unit": "not_applicable",          // the unit label in a series coded in units
      "sentence": "…",
      "sufferers": "humanity",
      "weight": "central",
      "how": "shown",
      "stance": "endorsed",
      "framing": "genetic",              // not_applicable unless `field` has "genetic"
      "acts": [3, 5],
      "agents": ["MI"],
      "evidence": ["…[wikipedia_en]"]
    }
  ],
  "none_reason": "not_applicable",       // with no entries, one sentence saying why
  "doubts": []
}
```

- Every field of the sheet's §2 is present in every entry, with one of its values.
- At most one entry per `warning` and `unit`, except `other`, which can repeat.
- Every `acts` order and `agents` id exists in the work's fact coding.
- `unit`: in a work whose fact coding has units, one of its unit labels; otherwise `not_applicable`.
- `evidence`: one or two lines. `none_reason`: a sentence when `entries` is empty, else `not_applicable`.
- Check your folder with the `runs/shared/code/warning_coding.py check` command your prompt gives; fix every
  error it reports and run it again until it reports none.
