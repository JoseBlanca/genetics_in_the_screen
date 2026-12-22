# Batch 2, main run: token costs (2026-12-21/22)

New tokens per agent (input + cache writes + output, from each headless session's final JSON in `logs/`;
cache reads not counted). Films in batches of 5 works, series one per batch. 96 works drawn, 91 settled.

| stage | role | agents | total | per agent |
|---|---|---|---|---|
| judgements | coder | 54 | 10.1M | 187k |
| conflicts | coder | 54 | 8.4M | 155k |
| warnings | coder | 54 | 6.7M | 124k |
| facts | coder | 33 | 5.6M | 169k |
| judgements | adjudicator | 27 | 5.4M | 199k |
| enrich | coder | 30 | 5.3M | 178k (series: undercounted, see below) |
| practitioners | coder | 54 | 4.9M | 91k |
| conflicts | adjudicator | 27 | 4.7M | 172k |
| scope | coder | 63 | 3.2M | 50k |
| tags (Sonnet) | coder | 25 | 2.2M | 88k |
| practitioners | adjudicator | 27 | 2.1M | 76k |
| tags | adjudicator | 8 | 1.7M | 216k |
| split | coder | 24 | 1.3M | 53k |
| trimming the episode dossiers | — | 12 | 0.9M | 72k |
| warnings | adjudicator | 26 | 0.8M | 31k |
| split | adjudicator | 2 | 0.1M | 54k |
| reviser | — | 1 | 0.1M | 98k |
| **total** | | **521 runs** | **63.3M** | |

Notes:
- Six runs failed on usage limits (5 scope, 1 enrich) and were re-run; their partial cost is in the totals.
- Series enrichment agents split their episodes among helper forks; the final JSON counts only the session's
  last turn, so some series show a few thousand tokens. The true enrichment cost is higher.
- Plan usage: the run took roughly 27% of a week (Max plan) and several 5-hour windows; a 5-hour window
  holds about 15M new tokens of Opus coders. `run_waves.sh` paced the waves with `usage_now.sh`.
