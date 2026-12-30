# What the sheet does not settle

- **Unborn recipient, parent as carer (tt1461321).** The father alters his son in the womb. `stance` can be `guardian_agreed` (he decides) or `cannot_decide` (the recipient). I took the first. The sheet could say which wins.
- **Adding a treatment for an opinion (tt1052344).** A doctor explains why medicines come first, and no result is told. Does the prescriber's own reason count as "what somebody thinks of it"? I took it that it does not.
- **A series of treatments (tt1052344).** When one follows another and the patient stays ill, is that a sign for `benefit` = `no` of each? I kept `not_told`.
- **Rehab for drinking (tt0855822).** `care` has no clear place for it when nobody says who gives it. I used `other`.
- **`familiar` when two worlds differ (tt0079339).** Medicine that is proven for the doctor is unknown to the village. The sheet does not say whose view counts. I used `ordinary` for her medicines; for the Caesarean and the injection both coders gave `new`, and I kept it.
- **More than six treatments (tt0079339).** Acts 2 and 11 are treatments beyond the six, and can only go in `left_out`, which is meant for acts that are no part of any treatment.
- **Benefit by sequence (tt10147266).** A good thing happens after the session and nobody links the two, although `acts.json` does (act 8, `caused_by` 6). Does `caused_by` count as evidence? I took it that it does not.
- **The undead (tt3409208).** Is becoming undead a death by the treatment? I used `not_told`.
- **`breach` and `stance` (tt3409208).** The maker denies a danger that others warn of, and the files do not show what he knew. `stance` = `deceived_or_not_told` with `breach` = `not_shown` may look inconsistent.
