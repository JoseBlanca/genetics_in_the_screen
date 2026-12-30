# Feedback, settlefacts-b11

What the sheet does not settle:

- **Abortion.** Is an abortion that no one presents as healing a treatment? In The Ape Woman one is advised so that the child is not born with the mother's condition, and refused (left out here). In Tuscaloosa one is done under gas on a confined patient; both coders took it as harm by the carer within the confinement, and it was kept so.
- **Refused or stopped.** When the patient flees before the treatment (Tuscaloosa), both values fit. Settled as `refused`.
- **`no_harm_sign` for a treatment never given.** `unharmed` or `silent` (Tuscaloosa)?
- **Benefit when the patient was perhaps never ill** (Tuscaloosa): `no` or `not_told`.
- **A grave crisis after an operation that is over by the end** (Vital Signs). The sheet excuses "distress on the way"; a shock that threatens life is more than that. Settled as `not_shown`, because the patient ends well.
- **Blood and `implied_donor`** (Vital Signs). The gift is no payment, but the donor is never mentioned. Settled as `implied_donor`.
- **More than six treatments** (Vital Signs). Orders of the treatments named in `beyond_six` can only go in `left_out`, where they look like no treatment. How finely one patient's care is split decides which other patients fall out.
- **Orders that show the result.** The graduation and the time-out (Unforgivable), or a flight from the treatment (Tuscaloosa): in `orders` or not?
- **Main treatment** when one causes the conflict and another is told at length (Anuradha).
- **Several endings** (The Ape Woman): the sheet does not say which to code. Ferreri's was used, as in `acts.json`.
