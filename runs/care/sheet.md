# Sheet: what an act of care does to the being

Each act listed was coded as "genetic care". Say what is done to the being cared for (`affected`). Read the passages of the dossier and the enrichment (`works/dossiers/<imdb_id>.md`, `.enrichment.md`; for a series the
episode dossiers they name in `works/dossiers/episodes/`) about that act, not from memory.

| `kind` | It is this when | Examples |
|---|---|---|
| `genome` | the act changes the being's own genetic material, on purpose: genes put in, taken out, repaired, switched or rewritten; or its cells or species are changed into others by a genetic agent; or it undoes such a change | gene therapy, a serum that rewrites the DNA, a cure that turns a mutant back |
| `body` | a biological intervention that changes the body, or what is in it, but not its genes: cells, tissue, organs, blood, antibodies, a vaccine, an antiserum, a hormone, an enzyme, a drug against a germ | a transfusion that heals, a vaccine, a transplant |
| `informed` | ordinary medicine, with nothing biological given, done **because of** what genetics tells: an operation, a common drug, a diet, watching over | a stomach removed because of an inherited risk |
| `diagnostic` | it only tests, examines or observes | a test, a scan |
| `shelter` | not medicine: it hides, rescues, frees, feeds or raises the being | a baby carried away from its pursuers |
| `not_shown` | the files do not let you say what the treatment does | "a cure" and nothing more |

Rules: the story's own account decides, not today's science. A technique called genetic is not enough: a genetically engineered virus given **to kill a germ** changes no gene of the patient (`body`); one given **to change the patient's
genes** does (`genome`). A treatment that failed or was partial is judged by what it was meant to do. An act on several beings: by what is done to most. When two fit, the higher in the table, and say so in the reason.

Output, a CSV with a header: `imdb_id,order,kind,reason` (reason: the fact in the files that decides, under 20 words, no commas or in double quotes).
