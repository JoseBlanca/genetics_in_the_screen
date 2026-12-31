# Feedback: facts-b30-c1

## (a) Rules that were unclear

- **Parentage of a donor-conceived child: `reproductive`, or also `genetic`?** (tt13244588, tt2946002). The appendix codes a child who looks for the donor as `reproductive` only, yet the line on the clinic doctor's own sperm gives the `conceal` both fields, and §5.4 makes any discovery or telling of `kinship` genetic. In tt13244588 ("Loli asks Raúl whether he is the donor of that number") I gave both, as `genetic` drives the story; in tt2946002 only `reproductive`, as `genetic` is not a settled field.
- **Custody and recognition of a child born of a technique** (tt11873484: "she now hires Abby to sue to get them back, and wins"). S1 (b) puts these acts on the thread; §5.4 does not say whether their field is `none` or `reproductive` with technique `none`. I took `none`.
- **Holding a person in order to experiment on them** (tt15242980: "Gemma is alive on the testing floor"). `confinement` is a technique of the fields of the mind, but it is described only for psychiatric institutions. I coded `confine`, field `none`, beside the experiment.
- **An experiment on the mind with a device in the body** (tt15242980). The enrichment lists `medical_research` for the test of the chip; the settled fields do not. I followed the settled fields.
- **Theft of reproductive material** (tt4657148: "Val decides to steal it"). Ordinary means (`none`) or the field with technique `none`? I took `none`.
- **A child tested at the wish of someone else, by its guardian** (tt13244588: "Loli gets Nicky's hair by brushing it hard, without telling him why"). The guardian is an agent, so she cannot be `proxy`; `no_one` hides that she agreed.
- **`practice_status` with agent `not_stated`.** The sheet says that an unnamed person is a human agent; the validator warns against a value (tt13244588 action 2, tt2946002 action 9). I kept `established`.

## (b) Values needed that the lists did not have

- An act for opening or stocking a sperm bank (tt4657148 action 1, coded as `use` of himself as donor).
- An act for giving up one's own rights over a child (tt11873484 action 10, coded `reject`) and for taking a child away from the other parent (action 12, also `reject`).
- An act for stealing a thing or a sample (coded `use`, as the appendix does for the stolen embryos of *Jurassic Park*).
- A `known_at_start` value for a tie that neither of the two knows but a third person does (tt2946002: donors and child; coded `secret_to_both`).

None was serious enough for a `proposals` entry: a listed value was close each time.

## (c) Most important places where the sheet did not decide, ranked

1. The field of acts about donor parentage (tt13244588, eight actions; tt2946002, three).
2. The field of custody acts that follow from a donor conception (tt11873484, five actions).
3. `medical_research` missing from the settled fields of tt15242980, against its enrichment.
4. Consent of Gemma to the tests (`overridden`): the reviewers disagree on whether she went to Lumon willingly.
5. `regime` of tt2946002: an ordinary technique, arranged against the law (`clandestine`).
6. The planned insemination of tt4657148, thwarted and not called off: `create`, `stopped`.

## (d) Units of series too thin to code

None: no work was coded in units. In tt11873484 the second season rests on short summaries (birth, waiver of rights, court case); it was still codable.

## (e) Minutes per work

Measured on the clock between checks, rounded; works 2 and 3 were checked together, so their split is a guess.

| Work | Minutes |
|---|---|
| tt15242980 | 2 (with the reading of the sheets) |
| tt11873484 | 1 |
| tt2946002 | 1 |
| tt13244588 | 1.5 |
| tt4657148 | 1 |

## Notes on the procedure

- Every `central_conflict` was written before its work was coded and never changed. The dossier of tt11873484 was opened before the coding of tt15242980 was finished, and each later dossier before the previous work's last check.
- The files were built with small scripts in `scratch/` (`b.py`, `w1.py` to `w5.py`, `build.py`); `scratch/quotes.py` found every quote word for word in the dossiers or enrichments. The project's `coding` skill was not read, as the prompt allows no other file.
- `dossiers/tt11873484.story.md` and `dossiers/tt13244588.story.md` exist but the prompt does not list them; they were not opened.
