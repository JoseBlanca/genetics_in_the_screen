# Feedback of facts-d02-c2

## (a) Rules that were unclear

- **Order in a time-travel story (G6)**, tt12837488. "Actions in the order they happen in the story" does not say whether that is calendar order or the order of causes. Emily 9 "time-travels 400 years into the past to visit David Prime as a child". I used the order of causes, because `caused_by` cites earlier actions; `backstory` has the same problem.
- **Gene therapy that is given (§5.1 A2, §5.2)**, tt0272880. A2 puts gene therapy under `modify`; a declined one is `care`. "I think we can treat it with an experimental genetic therapy" became `modify`.
- **Made or only weaponised germ (S4, §5.4)**, tt0826593. The film says "a biological weapon" and never that it was made or engineered. I coded no `create`, and technique `not_applicable` on the release.
- **How far the thread runs when the main characters carry inherited powers (S1)**, tt5981944. The family story, the murder of Giovanna and the attack on Trieste follow one another step by step.
- **How far the thread runs in a story about the care of a genetic disease (S1)**, tt1798194. The conflict is a broken bond between doctor and patient ("he cannot bring himself to tell Romain he is leaving"); a strict reading of S1 leaves most of it out.
- **`expression` on an unknowing `transmit` (§5.5)**, tt1798194. Nobody predicted the disease; I followed the example of *The Bad Seed* (`as_predicted`).
- **A transfusion wanted for what the donors inherit (§5.4)**, tt5981944. Ordinary medicine takes `not_applicable`; `by_heredity: yes` makes the act genetic. I used technique `none`.
- **An event that only the ending implies**, tt0826593. "Sydney's death in a staged-looking crash implies a cover-up". The sheet does not say when an implication is enough to name an agent. I used `contested` for the death and the Army for the release.

## (b) Values needed and missing

- `trait`: the virulence of a microbe ("It's becoming more and more lethal"); I used `ability`.
- `technique` and `act`: the transplant or harvesting of memories and consciousness (tt12837488); I used `use`, technique `not_applicable`.
- `expression`: a value for "it shows, and nobody had predicted it".
- No proposal was entered in the files; the closest value was usable each time.

## (c) Most important places where the sheet did not decide, ranked

1. Order and `backstory` with time travel (tt12837488).
2. The reach of S1 when the central beings are carriers of a variant (tt5981944, tt1798194).
3. A biological weapon never said to be made: `create`, technique, `regime` (tt0826593).
4. `modify` or `care` for a gene therapy that is given (tt0272880).
5. Reciprocal killings told differently by the sources (tt12837488, action 15): one action with agents who are also patients, or one per killing.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

Taken from the clock between validator runs; the reading of the sheet is in the first.

| Work | Minutes |
|---|---|
| tt0272880 | 2 |
| tt0826593 | 1 |
| tt1798194 | 1 |
| tt5981944 | 1.5 |
| tt12837488 | 1.5 |

## Validator warnings left

- tt1798194, action 1, and tt12837488, action 1: a product's outcome with valence `harm`. Both are shown suffered ("Tumours develop"; "It is common for back-ups to suffer deteriorations").
