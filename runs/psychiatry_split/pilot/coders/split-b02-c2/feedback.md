# Feedback, split-b02-c2

- **Fitness for duty (The Violet Hour).** The sheet sends an assessment for an employer to `other_ends`, but the same tests also lead to a planned lobotomy. I gave the tests both kinds. The sheet could say whether the first or the final use decides.
- **"Without their knowledge" against "the files say nothing" (The Inventor, The Violet Hour).** An opinion given to a relative, apparently behind the patient's back, went to `imposed_care`; surgery announced on the news, with consent "not stated", went to `care`. The line between them is thin. A rule for opinions given to third parties would help.
- **The deciding act is not in `activity_acts` (Prescription: Murder).** The psychiatrist's use of his patient as an accomplice (act 4) is left out of the list, yet it is the clearest `other_ends` of the work. "Take that list as given" and "an act missing from `acts.json` still counts" do not cover an act that is in `acts.json` but outside `activity_acts`. I counted it. The same doubt, less strong, arises with act 9 of Missing, which I did not count.
- **Comedy (The Violet Hour, De-Zanitized).** The sheet does not say whether ridicule without harm is a view of the activity. I took sustained ridicule as `negative` and passing jokes as `neutral`. A line on satire would make coders agree more.
- **Ordinary care by a villain (Prescription: Murder).** `neutral` or `cannot_tell` was unclear when treatment is only background.
- **Events that may be imagined (Missing).** The hypnosis may be part of the patient's fantasy; the sheet does not say how to weigh its harm.
- **Telling acts.** "The act takes the kind of what it is about" worked well, except when the telling is itself part of a consultation (De-Zanitized, act 7).
