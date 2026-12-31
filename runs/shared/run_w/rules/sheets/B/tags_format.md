# Tags trial: the coder's output (fixed for both sheets)

One file per work, `<imdb_id>.tags.json`, valid JSON, no null:

```
{
  "imdb_id": "tt…",
  "tags": {"<tag>": "yes" | "no", …},          // every tag in tag_list.json's hand_coded_in_trial, each exactly once
  "evidence": {"<tag>": "one line: the dossier fact or quote that makes it yes", …},   // one per "yes" tag
  "doubts": ["one line each", …]               // [] if none
}
```

A tag is `yes` only when the sheet's definition holds for the work as the dossier shows it. The
tag names are those of `tag_list.json`. `anthology` and the six metadata tags (`silent`, `short`,
`tv_film`, `miniseries`, `animated`, `anime`) are not coded by hand.
