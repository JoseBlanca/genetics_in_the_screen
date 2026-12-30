# Trial of the corrected sheets and of the third reader: result

2026-12-30. Not for coders. Plan, fixed before coding: `private/plan.md`. **No person has checked the coding, and all coders are the same language model:** agreement shows that the sheets are read alike, not that the answers are right. The main round started later the same day (`../main/`).

**The bar is met in psychiatry and in the 12 works together.** The run first stopped at its token limit; the last step, the third reader for the portrayal of 3 works, was run later the same day with Jose's approval.

## Agreement before settling

Unit: the treatment. Bar: 80%.

| | Psychiatry (9 works) | The other three (3 works) | All 12 |
|---|---|---|---|
| Listed by both coders | 30 of 32 | **8 of 12** | 38 of 44 |
| Benefit | 29 of 30 | 8 of 8 | 37 of 38 |
| Harm shown or not | 30 of 30 | 8 of 8 | 38 of 38 |
| What others pay | 30 of 30 | 7 of 8 | 37 of 38 |
| Portrayal | 29 of 31 | 10 of 11 | 39 of 42 |

- **Harm was rare:** both coders found it in the same 4 of 38 treatments (2 of 30 in psychiatry), and somebody else paying in the same 5. The agreement is mostly on its absence.
- **The other three** are one work per field, and test little. The 4 treatments listed by only one coder come from all three works; 3 of them hold none of the acts that brought the work into its field.
- **Weak slots:** whether an unharmed patient is shown or the story is silent (30 of 38), which acts make up a treatment (29 of 38). Every other slot reaches 92% or more in all.

## Third reader

- **Facts: 6 of 12 works** (3 of 9 psychiatric, all 3 others), nearly always for the list. They wrote their own answer first. After seeing the coders', they changed 8 deciding slots in 4 works: 7 to what both coders had, 1 to what one had. They also added one treatment outside the field.
- **Portrayal: 3 of 12 works** (*I Like Bats* T1 neutral; *Lunacy* T6 and *The Quickening* T5 negative). The third reader kept its first answer in all three. The counts below and `output.txt` are from before this step; it adds one settled value to the works' own treatments (*I Like Bats*, neutral).

## Settled facts

42 treatments: 32 of the work's field by its listed acts, 9 outside, and 1 of the field but missing from the earlier list (*Quills*: chair, leeches and flogging, proposed and refused). 4 were refused.

- **In comparable circumstances: 7 of 32, in 6 of 12 works** (5 positive, 2 neutral): 5 psychiatric works and the psychological one. The medical and genetic works drop out because others give something freely. No benefit told or shown keeps out 22 of the other 25.
- **"No harm shown" is mostly silence:** 20 of the 29 without harm. Of the 7 comparable treatments only 2 show the patient unharmed for both coders, so the check without silent cases will rest on few works.
- 12 of the 70 listed acts are in no settled treatment.

## What the sheet does not settle

- Easing death at the patient's request: a treatment, and is the death harm? Both coders and the third reader said yes to both.
- Volunteers who agree but do not know the danger: `given` or `taken`? Settled as `given`.
- Punishment given as a cure (*Lunacy*, *Quills*); rites, supernatural help, a layman talking somebody down.
- Someone forced to help give a treatment: `pay_supply` or `pay_crime`? Settled as `pay_supply`.
- A brain-dead donor who had agreed in life: `mindless_only` or not?
- Whether kind silence, or open force, is a `breach`; `familiar` for one carer's own unusual method.
- Portrayal of a treatment that is only offered, and of one that works in a single line.
- Refusal: `given` = `refused` also when the carer refuses what the patient asks for.
- The limit of six dropped a prayer in *Whipped Doggie*; only the coders' notes say so.

## Cost

1,286,725 tokens in all: 1,209,475 at the first stop, against 1.0 million estimated and a limit of 1.2 million, and 77,250 for the last step. Per work and reader: facts 22,803, third reader 32,475, portrayal 19,473. The limit was passed by 9,475 because the check used the pilot's lower rate.

**Main round, 319 works:** 27.0 million for the coders. With third readers, 34.7 million if they are needed as often as in the 12 works, 38.6 if as often as in each group here (the "others" are only 3 works).

## Checks

Four code reviews, one by category. Two recounts from the raw files, written apart, match every agreement figure. Fixed after them: the build stopped at one main-round work that has two packets; the work of two fields was compared on both lists joined; the cost check now uses one measured rate per stage, skips finished coders, and checks the rules before and after each stage; reasons for exclusion are printed as coded; acts left out are kept in the settled files; more tests. The corrected scripts were not reviewed again. All 319 packets were built once in a scratch folder. Not changed: differences in acts or recipients do not call a third reader, but are reported.

`private/as_run/` holds the versions that ran; `rules.sha` matches those copies. Files: `private/output.txt`, `private/treatments.csv`, `private/results.py`.

## Resumed

2026-12-30, later. `rules.sha` was made again for the last stage (settleview) with the corrected scripts; sheets and prompts are those of the first part. The first checksums are in `private/as_run/rules.sha`.
