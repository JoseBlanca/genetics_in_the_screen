# Feedback, facts-b10-c1

## (a) Rules that were unclear
- **§4.1 `origin` / §5.1 A2, faster growth of an engineered product** (tt0840304, *Ice Spiders*: "growth also came from hormones, steroids and high-calorie food, beyond what 'genetic manipulation alone ever could.'"). Growth is excluded from genetic change, but the sheet does not name the act for a non-genetic change to a genetic product. Coded `use`, experimental.
- **§5.4, trait of a discovery about a non-genetic change to a product** (tt0840304, Sommers finds that Marks "had accelerated the growth factors"). `origin` covers "whether something was made, changed or is natural"; it does not say whether a non-genetic change counts. Coded non-genetic.
- **§5.2, a pathogen that kills and then transforms** (tt0780583). A1/A2 give `modify` by `contagion`, but death is an outcome of the same action; I put `life:harm` and `body:harm` on the `modify`.
- **§5.2, a vaccine hidden in a child's body** (tt0471589: "they hid it in their child"). One sentence is a `care` and a `conceal`; coded as two actions.
- **S10, an inborn chromosome condition with no word on the parents** (tt0460745: "I was born with an extra X-chromosome"). Whether a `transmit` is due when no parent or inheritance is mentioned is not said; nor what `expression` means when nobody predicted anything. Coded with `not_stated` as agent and `as_predicted`, after the *Bad Seed* example.
- **§5.6, one topic per `discover`** (tt0460745). One test gave two findings (the baby is not his; the extra X and sterility). Joined in one knowledge participant.

## (b) Values needed and missing
- `technique`: a chromosome count (karyotype) has no value of its own, and `molecular_test` does not clearly cover it.
- No proposals were made; the closest values were used.

## (c) Where the sheet did not decide, ranked
1. tt0840304, action 2: Marks's acceleration as `use` or as `modify`. It decides whether the act behind the killings is genetic.
2. tt0663234, action 5: motive (`belief`, or `wealth`/`reputation`) and foresight of the deaths (`intended` or `foreseen`) of a scientist who releases germs "to save lives".
3. tt0780583, action 2: how Kelly was infected and whether it was meant to save her; coded as the virus's own act.
4. tt0471589, action 15: Rock gives his blood and does not survive, already injured; the cause of death is not stated.
5. tt0663234, action 2: a second laboratory's strain, called engineered but with no making described, coded as a `create`.
6. tt0780583 and tt0840304, `regime`: secret work with some official backing, `clandestine` or `exceptional`.
7. tt0471589, action 7: "on someone's orders" read as Goodman's.

## (d) Units too thin to code
None: no work of this batch is coded in units.

## (e) Minutes per work
From the clock times of the runs, rounded up; reading the sheet is not included.

| Work | Minutes | Actions |
|---|---|---|
| tt0471589 | 3 | 16 |
| tt0663234 | 1 | 16 |
| tt0460745 | 1 | 16 |
| tt0780583 | 1 | 16 |
| tt0840304 | 1 | 20 |

## Notes
- The validator leaves one warning, on tt0460745 action 1 (`reproduction:harm` on a product). Kept: the sterility is shown as suffered.
- The JSON files are written by the scripts in `scratch/` (`lib.py`, `w1.py` to `w5.py`), which also check that every quote is found in the dossier or the enrichment.
