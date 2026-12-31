# Blind validation: design and cost

**Approved and done on 2026-12-31.** Results in `blind_results.md`. The text below is the design as approved.

## What the readers get
- `sheet.md`: 26 everyday activities, genetic and not, with neutral names. It does not mention genetics, the search or the question.
- Four packets, 82 passages of 25 lines, in random order, with a code and nothing else: no title, year, mark on the line, or search word.
  The line that triggered the search falls at a random place in the passage.
- The key (`blind/key.csv`) stays with the session. The packets are in `scratch/blind/`, which git ignores.

## The passages
| Found by the search as | Passages |
|---|---|
| a genetic application: 11 applications, up to 4 each | 42 |
| a comparison without genetics: 10 kinds, 2 each | 20 |
| a setting with neither: 10 settings, 1 each | 10 |
| none of these | 10 |

None comes from a film or series used in Phase A, read for precision, or held for R012. Each film or series appears once.
Six applications have no blind passage, because no unread title was left: hormone in milk, carrier tests, newborn screening, germ
comparison, tumour tests and inherited cancer risk. For these, this session's readings are all there is.

## Procedure
1. Two readers for each packet, each in a fresh session, not seeing each other's answers.
2. Agreement is reported before anything is settled: on whether each activity is there, real or figurative, and how far it goes.
3. A third reader only where they differ.
4. Then the key is opened: precision of the search, and activities the search missed in the other 40 passages.

## Cost
The packets were measured: 78,000 characters, about 21,000 tokens in all. The rest is **assumed**: about 25,000 tokens for each reader to
start (instructions and project files) and 60 tokens for each answer row. In R006 one whole reading cost 18,000 to 27,000 tokens.

| | Sessions | Tokens |
|---|---|---|
| Two readers, four packets | 8 | about 270,000 |
| Third reader, if they differ on 40% | 2 | about 75,000 |
| **Expected** | **10** | **about 350,000** |
| **Ceiling proposed** | | **600,000** |

Cheaper: each reader takes all 82 at once, 3 sessions, about 170,000. Long lists make careless readers, so this is not recommended.

## What it can and cannot show
- If 30 of the 42 are right, precision is 71%, with an interval from 56% to 83%. That is for all applications together. With 4 passages
  each, nothing can be said of one application.
- Agreement between readers on 82 passages, mostly on clear cases.
- **Not** how much the search misses in the archive: 40 passages outside it are far too few for rare events.
- **Not** long series or television before 1990 (`limits_of_the_validation.md`).
- The readers load the project's instructions, which say that the project is about genetics. That cannot be hidden.
