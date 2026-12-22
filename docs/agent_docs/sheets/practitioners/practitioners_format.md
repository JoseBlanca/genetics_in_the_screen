# Practitioners output format (draft 2, 2026-12-20)

One file per work, `<imdb_id>.practitioners.json`, valid JSON, no `null`:

```
{
  "imdb_id": "tt…",
  "coder": "<agent label>",
  "records": [
    {
      "participant": "NE",                     // the id from the list you were given
      "unit": "not_applicable",                // the unit label in a series coded in units
      "traits": {                              // every trait of the sheet, each exactly once
        "capacity": "clinician",
        "fixation": "not_shown",
        "overreach": "not_shown",
        "attitude_to_own_work": "not_shown",
        "warmth": "not_shown",
        "mental_state": "not_shown",
        "manner": "not_shown",
        "practical_sense": "not_shown",
        "life_outside_work": "not_shown",
        "method": "not_shown",
        "works_with": "alone",
        "organisation": "not_shown",
        "fate": "not_shown",                   // §4: how it ends for them
        "fate_as": "not_shown",
        "remorse": "not_shown",
        "redemption": "not_shown"
      },
      "evidence": {                            // one line for each trait not `not_shown` or `not_applicable`
        "capacity": "\"I was a very peculiar doctor in those days, trying to find treatments for diseases\" [dialogue]",
        "works_with": "\"Now I'm the only game in town\" (the last doctor left, drawing Richie's blood) [dialogue]"
      },
      "changes": []                            // or [{"trait", "to", "when", "evidence"}]

    }
  ],
  "doubts": ["one line each: person, trait, chosen, alternative, why"],
  "proposals": ["a trait or value the sheet lacks, with the case"]
}
```

The example is a shape only, partly filled from *The Omega Man*'s enrichment (Neville); it is not a
complete coding of him.

- `records`: one per person on the list, or one per person and unit in a series coded in units.
- `changes`: only for the traits of §3, never for those of §4.
- `when`: the moment of the story where the change shows, in a few words ("after the fusion
  begins").
- Values: only those of the sheet's table, or `not_shown`. When `capacity` is not `scientist` or
  `clinician`, the eight scientist-only traits (sheet §3) are `not_applicable`, with no evidence and no change.
  When `capacity` is `other`, `overreach`, `attitude_to_own_work` and `organisation` may also be
  `not_applicable` (no evidence).
