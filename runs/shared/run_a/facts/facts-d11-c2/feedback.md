# Feedback of facts-d11-c2

Work: tt19355272, Guilty Minds (units: Ep 4 "Spermaa", Ep 8 "Plan Your Baby").

## (a) Rules that were unclear

- **`origin`: `assisted` or `selected`** for a child conceived by IVF whose embryo was chosen. Ep 8: "they had a female embryo without the risk and chose the male one". Coded `selected`.
- **Donor: `source` of the `create`, or a `use` of its own** (§5.2, two rows). Ep 4: "it was her third IVF attempt, with a donor". Coded `source`, because nothing is told of the donation.
- **`practice_status` on a `discover` by outsiders.** The sheet limits the slot to acts that carry out, order, decline or end a practice, but the validator requires a value on every `discover` of a field. Ep 8: the lawyers find out what the clinic does. Coded `not_stated`.
- **Consent after an ambiguous warning.** Ep 8: Dr. Khatri "mentioned a risk but no disorder, and gave the impression that it was not real". Coded `agreed`; `deceived` is defensible.
- **Agent of an IVF whose performer is not told.** Ep 4: only the patient is known. Coded the patient as agent and as `source`.
- **`transmit` beside a `create`** for the same child: both have the child as `product`. The sheet implies it (§5.4, `technique`), but does not show it in an example.

## (b) Values needed that the lists did not have

- An act for a settlement between parties in a dispute. Ep 8: "The case is settled with a non-disclosure agreement". Coded `conceal`, which records only the non-disclosure half.
- No clean `claim` for ideas about rights at work (dismissal for maternity). Coded as an abstract `practice` with `field: none`, so nothing was proposed.

## (c) Where the sheet did not decide, ranked

1. The clinic's coded warning (Ep 8) is a test, a telling and a selection at once: coded as `discover`, `reveal` and `create`.
2. Whether the Vermas are also agents of the choice of a male embryo, with purpose `shape_heredity`: coded yes, from Mrs. Verma's admission in the mediation.
3. How the case ends: Ep 8 as above; in Ep 4 it is not told whether a judge rules or the company settles, coded `accept` by the company.
4. How far the dismissal case (Ep 4) is on the thread: the dismissal follows from the pregnancy, not from the IVF as such. Coded by S1 (c); the rule of not hiring married women was left out.
5. Both units are over the target of 10 actions (13 and 17).

## (d) Units too thin to code

None.

## (e) Minutes per work

- tt19355272: 5
