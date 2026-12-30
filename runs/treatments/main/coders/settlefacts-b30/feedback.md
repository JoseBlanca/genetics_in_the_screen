# Feedback, settlefacts-b30

What the sheet does not settle:

- **Death by the carer's hand (Forensic, tt10187680).** When `harm_from` is `carer` and the harm is the recipient's death, is `died` `yes`? The slot says "of the treatment". The counsellor orders his former patient to kill himself, years after the counselling. I put `yes`, so that `died` and `harm` tell the same story. How long after the care a harm may come and still count as its harm is not said either.
- **Which acts make up a treatment.** Acts where the carer turns the care against the patient (Forensic, act 11), drills the patient in its rules (The Elephant Man, tt0166593, act 8), or hides it afterwards (Eye for an Eye, tt7967412, act 11) are neither preparing nor giving it. I took in the first two, on which other slots rest, and not the third.
- **`risk` when death is what is asked for (Eye for an Eye, tt7967412, T4).** The death is the aim and not a danger. I put `accepted`; `not_applicable` would also be reasonable.
- **`lasts` when the benefit is company (The Elephant Man, T2).** The friend is sent away but the patient is said to be more normal: is the benefit the friendship or its effect?
- **`pay_crime` when the carer kills for an aim beside the care.** Both coders gave `taken` in Die Physiker (tt0058468: nurses used to keep the patients shut in) and `nobody` in Eye for an Eye (tt2459792: killings that may give the patients closure). I kept both, but the line between them is thin.
- **`benefit` for a patient who feigns the illness (Die Physiker).** Nothing can be cured: `no` or `not_told`? I kept `no`, which both gave.
