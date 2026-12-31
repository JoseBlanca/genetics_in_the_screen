# Feedback, facts-b28-c1

## (a) Rules that were unclear

- **A genetic tie when `genetic` is not a settled field** (§2.1, `fields`). *Schoggiläbe*: "She is therefore the mother of both Claire and Hans-Konrad"; *Ha dicho papá*: "a close relative of his is of oriental origin". Followed as written: field `reproductive`, trait `none`. The kinship or ancestry is then visible only in the relations and in the name of the topic.
- **A natural conception that matters because of the technique.** *Fafner*: "the first natural conception in thirty years". A1 sends a new being to `transmit` (inherited variant) or `create`, and every `create` outside the listed exceptions is genetic. Coded as `accept`, with the conception as an outcome.
- **Giving made children to foster parents.** *Fafner*: "An organization gives some of the children to people who could not have a baby". Coded as `raise`, field `reproductive`, technique `none`; the field could also be `none`.
- **Making and implanting told as one thing.** *Fafner*: a "factor" is implanted, yet the children are "products of genetic engineering". The sheet does not say whether the origin is then `engineered` or `assisted` changed to `altered`.
- **A sperm bank and an insemination that is not told.** *The Dude in the Dam*: "Whether the bank did inseminations or only supplied sperm is not stated". Coded `donation` alone on the `create`.
- **A funder who neither orders nor founds** (§5.8, `instigator`). *Inspector Lewis*: Rose pays for the latest round only. Coded as instigator.
- **Leaving someone to die after locking the door.** *Schoggiläbe*: "has locked the office door, watches, and does not help". Coded as a declined `care`; locking the door is more than declining.
- **`by_heredity` when the patient's nature was implanted, not inherited.** *Fafner*, holding back the chromosome changes.

## (b) Values needed and not in the lists

- No act or purpose for watching one's own donor-conceived children in secret (*The Dude in the Dam*, "like trophies"); left out.
- No `claim` for "a child will mend the marriage" (*Ha dicho papá*); the father's suggestion takes a practice of no field as its topic.
- `technique_care` has no value for a transfusion (*Inspector Lewis*): `other`.

No entry was written in `proposals`: none of these was needed to code a slot.

## (c) Where the sheet did not decide, most important first

1. *Fafner*: one `create` or a `create` and a `modify` for the children, and so their origin.
2. *Inspector Lewis*: one `create` for all the IVF rounds (S3), although earlier ones failed and Felix's part in them is not stated.
3. *Schoggiläbe*: declined `care` or `damage` for Claire's letting Mathilde die.
4. *The Dude in the Dam*: how far the murder is on the thread. The affair, the laugh and the killing are coded because Nolan, the donor, is central (S9); the HCG and the trainer's fight are not.
5. *The Dude in the Dam*: the bot fly as `use`, with Hodgins as both the one who studies and the host.
6. *Fafner*: the agent of the loss of fertility, which has two explanations.
7. Number of actions above the target in *Fafner* (24, target 15) and *The Dude in the Dam* (18, target 10).

## (d) Units too thin to code

None of the works is coded in units. *Ha dicho papá* is `thin`: no source tells the ending, and whether a child is born is not stated, so its `create` has no product (the validator's warning is left standing).

## (e) Minutes per work

Clock time, from the validator runs, rounded:

| Work | Minutes |
|---|---|
| *Ha dicho papá* | 1, after reading the sheets |
| *Fafner* | 3 |
| *The Dude in the Dam* | 2 |
| *Schoggiläbe* | 1 |
| *Inspector Lewis* | 2 |

In *Fafner*, one action (Bertrand's `argue`, order 18) was missing at the first validation; `scratch/fix_fafner.py` inserted it and renumbered the later ones.
