# Feedback, facts-b17-c1

## (a) Rules that were unclear
- **Mind-control experiments when `psychological` is not among the settled fields** (tt28526239). §2.1 puts "an experiment on people's minds" in `psychological`; the enrichment does too ("SPARK programme | psychological"), but the settled fields are `medical_research` and `psychiatric`, and the sheet forbids joining these two. I coded the chemical and its trials as `medical_research`, and only Indira's choosing of victims through her hospitals and the covert antipsychotics as `psychiatric`.
- **Joint `reveal` of a story on two fields that may not be joined** (tt28526239, action 22: "has proved a 'medical mafia' behind the suicides"). One act of telling concerns both; I kept both fields, and the validator warns.
- **Developing a gene remedy when `medical_research` is not settled** (tt3105254, action 4: "he makes it"). Coded `genetic` only.
- **A serum with no biological word that transforms a person** (tt3105254, action 7: "injects Osborn with goblin serum"). §4.1 makes the transformed person `altered` and A2 gives `modify`, but the "unclear remedy" row makes the serum a drug, not genetic. I coded `modify`, `genetic`, technique `not_stated`.
- **A weapon germ announced for the next morning** (tt28526239: "A plan to bind the formula to the COVID virus and spread it was to be launched next morning"). "Plans never carried out are not coded" meets "a germ that researchers develop is a `create`". Not coded.
- **`rule` by a judge who orders someone to practise medicine** (tt2964360, action 5). It orders the field's practice, so `medical`, but no value of `technique_care` fits; I used `none`.
- **A premature birth nobody caused** (tt29535757: "his son is being born, before time"). It has no act of its own; it appears only as a `life_stage` change and in the `success` of the rest order.

## (b) Values needed and missing
- `technique_care`: blood transfusion or donation (tt23905068, action 4) and splinting; both went to `other`. Ordered rest (tt29535757, action 4) too.
- `relation`: uncle, aunt, cousin (Dew and Da, Dew and Pratin in tt23905068; Edith in tt29535757): kinship other than parent and sibling cannot be recorded.
- No proposals were written in the files: `other` was close enough.

## (c) Where the sheet did not decide, ranked
1. The field of the SPARK experiments (tt28526239), above: it decides the field of five actions.
2. The goblin serum: genetic or a drug (tt3105254, action 7).
3. Whether the end of the SPARK programme is a stated `halt` (tt28526239, action 18): inferred from Rudra's death and "no records".
4. Who killed Ananya, Kavitha and Durgi, and how (tt28526239, action 12): David on Rudra's orders, from "kills witnesses on orders".
5. Consent of Connors (tt3105254, action 6): a written request, then resistance while he is the Lizard.
6. Whether Lisa's choice of Normal over her wedding is on the medical thread (tt2964360, actions 13 and 14).
7. `access` in tt2964360 (`unequal`: concierge doctor against a poor town) and in tt29535757 (`universal`, though "the ambulance won't come").

## (d) Units too thin to code
None: no work is coded in units. tt23905068 is thin in evidence (subtitles without speaker labels, no recap).

## (e) Minutes per work
Approximate; the works overlapped, since the next dossier was opened while the previous one was being validated.

| Work | Minutes |
|---|---|
| tt23905068 | 1 |
| tt28526239 | 2 |
| tt29535757 | 1 |
| tt2964360 | 1 |
| tt3105254 | 1 |

`scratch/` holds the scripts that wrote the files (`w1.py` to `w5.py`, `lib.py`) and `check_quotes.py`, which found every quote in the dossiers. Running a `w*.py` again overwrites that work's file (the validator's filled defaults are lost until `--fill` is run again).
