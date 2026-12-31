# Batch 4, main run: token costs (2026-12-23/24)

New tokens per agent (input + cache writes + output, from `launch.md`; cache reads not counted). 100 works drawn: 98 settled (96 in full, 2 for tags only), 2 out (one of them after it was coded in full).

| stage | role | model | agents | total | per agent |
|---|---|---|---|---|---|
| judgements | coder | Opus | 66 | 12.1M | 183k |
| conflicts | coder | Opus | 66 | 10.6M | 161k |
| warnings | coder | Opus | 66 | 8.1M | 122k |
| facts | coder | Opus | 40 | 6.8M | 171k |
| judgements | adjudicator | Opus | 33 | 6.1M | 186k |
| practitioners | coder | Opus | 66 | 5.9M | 90k |
| enrich | coder | Opus | 17 | 5.8M | 339k |
| conflicts | adjudicator | Opus | 33 | 5.5M | 167k |
| scope | coder | Opus | 68 | 5.3M | 79k |
| enrich | coder | Sonnet | 17 | 3.7M | 215k |
| tags | coder | Sonnet | 30 | 2.7M | 89k |
| practitioners | adjudicator | Opus | 33 | 2.5M | 75k |
| tags | adjudicator | Opus | 8 | 2.0M | 247k |
| split | coder | Opus | 34 | 1.9M | 56k |
| warnings | adjudicator | Opus | 31 | 1.0M | 33k |
| revision | reviser | Opus | 1 | 0.1M | 127k |
| **total** | | | **609 runs** | **80.1M** | |

Notes:
- The enrichment of one series was run twice (a safety filter stopped the first run). Five enrichment agents started twice by mistake were stopped after half a minute and are not counted.
- Series enrichers may use helper agents that the final count leaves out, so the enrichment may cost more.
