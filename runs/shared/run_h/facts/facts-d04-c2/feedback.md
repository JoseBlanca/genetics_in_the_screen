# Feedback: facts-d04-c2

## (a) Rules that were unclear

- **Harm done to make others find a cure** (tt3949936, "she poisoned the town at the summer party so that someone would solve the puzzle"). A3 gives `damage`; "made to serve another's ends" gives `use`. The sheet has no case for harming people as a step of a search. Coded `damage`, `medical_research`.
- **`by_heredity` for an induced mutant** (tt4935110, "They started beating me, calling me a mutant"). The rule says "because of what the patient inherits", but its list includes status and a designed nature. Coded `yes`, which also makes acts by lay people (selling Gu out, the beating) genetic.
- **`practice_status` on those acts.** §5.5 gives `not_applicable` to an exclusion or an attack by someone who is no scientist or clinician. The validator accepts that on the beating (`damage`, tt4935110 action 11) but reports an error on the sale (`use`, action 5), where I had to write `not_stated`.
- **Unnamed human agents.** §5.5 says "an unnamed person is a human agent", but the validator warns when the agent is `not_stated` and `practice_status` is given (tt3949936 action 20; tt4218998 actions 8 and 10). I kept the sheet's reading.
- **A drug trial run by analysts of the mind** (tt4218998). "Psychiatry and psychology are never also `medical_research`", yet the settled fields and the enrichment give the one trial both. Coded both on the trial, its refusal and its halt.
- **Behavior analysts** (tt4218998, "criminal behavior analyst"). `profession` does not say whether an analyst trained in criminal psychology who experiments on people is a `psychologist` or no clinician. Coded `psychologist`.
- **`expression` on a non-genetic `create`** (tt3949936, tt4218998: a poison, an antidote, a drug). It asks whether the trait shows as designed, but the trait is `none`.
- **Religious claims about recovery** (tt6245644, "it will only get worse because the two have not accepted God"). Unclear whether this is an idea about what medicine can do. Coded as `practice`, `denies`.

## (b) Values needed that the lists did not have

- `relation`: a remoter descent (Kadri, great-granddaughter of Paul Veenre, tt3949936). Not coded.
- `act`: buying a company or pricing a product (Ogwang and Vector 9, tt4935110). The pricing is coded as `use` of the product; the purchase only as a change in a relation.

No formal `proposals` entry was made.

## (c) Most important places where the sheet did not decide, ranked

1. tt4935110: whether Gu's change is a `modify` (whether the protein alters Gu's genes is not stated), and `by_heredity` for an induced mutant.
2. tt3949936: Kadri's poisoning as `damage` or `use`, and its field.
3. tt4218998: consent of the imprisoned subjects (`coerced` from one unlabelled line, or `not_stated`).
4. tt4935110: the withheld way back as `genetic` and `medical`, or `medical` only.
5. tt4218998: `access` when the State experiments on prisoners in one secret project (`not_applicable` or `imposed`).
6. tt4935110: the order of the examinations, the beating and the hanging attempt, which the dossier does not give.

## (d) Units too thin to code

No series in this batch. Two films are coded `thin` because their ending is not told: tt4218998 and tt6245644.

## (e) Minutes per work

Taken from the clock at each validation, rounded; they include reading, and the first includes the sheets.

| Work | Minutes |
|---|---|
| tt3949936 | 2 (plus later corrections, counted in the next) |
| tt4218998 | 2 |
| tt4935110 | 2.5 |
| tt6245644 | 1 |
