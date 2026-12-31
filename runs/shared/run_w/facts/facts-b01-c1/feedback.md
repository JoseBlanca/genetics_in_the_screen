# Feedback, facts-b01-c1

## (a) Rules that were unclear

- **Choosing the parents for what they are: is it `selection`?** (§5.4 `technique`). tt0017621, tt0020635, tt0044344: "he chose criminal parents because 'criminal tendencies' are easier to trace". I wrote `assisted_reproduction`, `selection`. The same question in tt0046416, where the doctor picks donors by family history.
- **An act that is genetic by its technique when `genetic` is only a mention** (§2.1, S1). tt0046416, action 10: the insemination moves the plot as `reproductive`; the choice of donor ("the donor is chosen by his and his family's background") is the genetic mention. I gave the act both fields.
- **Semen taken from an executed man: `donation` or not?** (§5.4 `technique_reproduction`). The three Alraune films; I wrote only `insemination`. In tt0046416 and tt0049236, with a living donor, `insemination`, `donation`.
- **Harm done by a product with no stated tie to its making** (S1 b). tt0020635: the crash with Raspe, the broken engagement, Wölfchen's drowning. The dossier says in general that the experiment's outcome "is a woman who brings ruin on those around her". I coded them on the thread.
- **Fertility tests: `medical` or `reproductive`?** (§2.1). The sheet gives infertility with only tests to `medical`; the enrichment of tt0049236 lists the tests as `reproductive`. I followed the sheet.
- **Two versions of one film** (no rule). tt0049236: the full plot is of the television version, which has no insemination; the cinema film has it, but its plot is not told.
- **`practice_status` on an exclusion by a clinician** (§5.5). tt0044344, action 8: Frank, a medical student, leaves Alraune because of her origin. This carries out no practice, but the validator does not accept `not_applicable` there; I wrote `not_stated`.
- **`practice_status` when the agent is `not_stated`.** The sheet says that an unnamed person is a human agent; the validator warns on tt0049236, actions 12 and 14. I kept `not_stated`.
- **`medical_research` beside `reproductive`.** The validator warns, but the sheet says that developing or testing a technique of reproduction takes both. I kept both in the three Alraune films, on the insemination and on the reveals of it (tt0020635 action 15; tt0044344 actions 6 and 17).

## (b) Values needed and not in the lists

- `claim`: none fits an idea about illness that is neither heredity nor a practice (tt0049236, "women denied motherhood become neurotic and finally physically ill"); I used `health`.
- `act`: none for blackmail (tt0044344, Mohn; coded through the `reject` that answers it).
- `argue` needs an idea or practice as its topic; urging a course about a bond has none (tt0049236, Kolb urges Georg to release Barbara; left out).
- No `proposals` entry was made in the files: a close value was found each time.

## (c) Where the sheet did not decide, most important first

1. Which version to code when the sources tell two (tt0049236).
2. Whether harm by a product is on the thread when only a general sentence ties it to its making (the Alraune films).
3. `borne_out` of "heredity decides character" when the being harms others as predicted and then changes, or dies, for love: `mixed` in tt0017621 and tt0044344, `yes` in tt0020635.
4. `expression` when the maker asks a question or argues against heredity: `contrary` in tt0017621, `as_predicted` in tt0020635, `partly` in tt0044344.
5. Whether choosing parents is `selection`.
6. `by_heredity` when a person is left, or gives someone up, on learning an origin (tt0044344 actions 8 and 16; tt0020635 action 20).

## (d) Units too thin to code

None: no work is a series.

## (e) Minutes per work

Clock times were noted at the validator runs only, so the split between tt0020635, tt0046416 and tt0044344 is not measured.

| Work | Minutes |
|---|---|
| tt0017621 | about 2 |
| tt0020635, tt0046416, tt0044344 | about 3.5 together |
| tt0049236 | about 1 |

Checks: the validator ends with 0 errors in 5 files; `scratch/check_quotes.py` found every quote in the dossier or the enrichment (citations and quotation marks set aside).
