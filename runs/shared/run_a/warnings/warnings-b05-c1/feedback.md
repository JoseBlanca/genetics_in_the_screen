# Feedback, warnings-b05-c1

## Where the sheet was unclear or forced a choice

- **Fields that are only a mention** (§1, W1; tt1720189). The castration and past sterilisations are medical, and medical is a mention. I read "a field that drives the story" as excluding mentions, so they are not entered. The sheet could say so outright.
- **`sufferers`, `subjects` or `individuals`** (§2; tt1720189, tt1726378, tt1743847, tt1985176, tt27411207). A single patient under ordinary care fits both "people treated" and "other particular people". I used `subjects` for all patients.
- **A6 and ordinary drugs** (tt1726378). A6 covers untested treatments only. Side effects of an established drug have no code and went to `other`.
- **Wrong treatment with no stated harm** (W3; tt1726378). The team treats two illnesses the patient does not have and starts a brain biopsy. W3 counts an error "that harms a patient"; the files state no harm, so it is not entered.
- **D2 and illness** (tt1726378). D2 does not say whether it covers rejection for a mental illness ("what they carry"). Not needed here, as the husband only wavers.
- **C3 outside genetics** (tt1985176). C3 names genetics, but choosing a donor for a perfect blond child is coded as reproductive only. No harm follows from the plan, so it is not entered; with a harm, it would have had to go under `other`.
- **One harm or two** (W7; tt1985176). One mix-up overrides the mother's choice and confuses the child's tie to her father. Entered as two (`other` and C4).
- **`stance` in comedies** (tt1985176, tt27411207). The harm is real, but the accident or error ends in love. I used `endorsed`; the sheet covers hostility that ends well, not errors that end well.
- **Remarks** (W1, W7; tt1743847). A danger only spoken in a narration is entered as `passing`, `voiced`; it is not clear how slight a remark may be.

## Dangers under `other`

- tt1720189: Doctors will force brutal treatments on people in their power, to break and control them, and call it therapy.
- tt1726378: The medicines doctors give to treat an illness will themselves make the patient sick.
- tt1743847: Doctors will dismiss a patient's complaint out of arrogance or neglect, and the patient will get worse.
- tt1743847: Doctors who work exhausted will make errors that kill their patients.
- tt1985176: Those who provide assisted reproduction will make mistakes and give people a child by someone they did not choose.
- tt27411207: Doctors will tell healthy or mildly ill people that they are dying, and the false diagnosis will harm them.

## Minutes per work

Not measured per work: the five were read and written together. From the first clock reading (15:36:38, after the sheets and tt1720189 had been read) to the clean check (15:37:37) it took about 1 minute for all five.

## Procedure

The check was run once, after all five files were written, not after each work. It reported no errors.
`scratch/show_facts.py` prints the fact codings without their default values; four of the five were read that way (tt1720189 in full).
