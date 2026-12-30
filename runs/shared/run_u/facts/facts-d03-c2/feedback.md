# Feedback, facts-d03-c2

## (a) Rules that were unclear

- **Agency of a hypnotized person** (tt1229164, "They all had the same blank stare"; tt2475226, "hypnotizes her to kill"). The key has "programmed creatures" under `instinctive`, but does not name people acting under hypnosis. I coded Miss Bisby `instinctive` and Audrey `intentional`, because Audrey goes looking for victims.
- **A treatment whose good faith is in doubt** (tt10887736, "drugs and ghost stories"; tt2459792, Marsh's counseling). §5.2 separates treatment meant to help (`care`) from treatment done to harm (`damage`). It does not say what to do when the aim is never stated. I kept `care`, with a doubt.
- **Death in a session** (tt1311082, "Julian is killed during it"). `use` with a death as its outcome, or `damage`? The agent denies killing and reviewers say she kills.
- **`practice_status` of a `substitute`** (tt10887736, posing as Terry's therapist). The sheet suggests `not_applicable`, since no practice is carried out. The validator refuses that value on an act of a field, so I wrote `not_stated`.
- **`practice_status` with an unnamed agent** (tt1311082, action 2). The sheet says that an unnamed person is a human agent. The validator warns when the agent is `not_stated`. I left the value.
- **Planted DNA** (tt2459792, "to leave Jarvis's skin cells on them"). A `conceal` of a genetic fact, but `technique` could be `none` or `not_stated`. I chose `none`.
- **A test only asked for** (tt2459792, the father's note). "Plans never carried out" are not coded, while ordering a practice is an act of the field. I coded it, `unresolved`.

## (b) Values the lists did not have

- `motive`: loneliness (tt1311082, "she is alone and wants somebody like her"). Proposed in the file.

## (c) Where the sheet did not decide, most important first

1. `care`, `use` or `damage` when the practitioner's real aim is hidden or contested (tt10887736, tt1311082, tt2459792).
2. Agency of people acting under hypnosis (tt1229164, tt2475226).
3. One participant or two when a person may be a form of a being (tt10887736, Jan and the being).
4. Guilt that the story implies and does not prove: `contested` with a candidate, or the candidate alone (tt2459792, Marsh; tt1311082, Alan).
5. Killings by a patient before the treatment acts on them, which another film's footage brings in (tt2475226, the rape and the first killing): left out.

## (d) Units of series too thin to code

None: no work was coded in units.

## (e) Minutes per work

From the clock readings between validator runs, rounded; the first includes reading the sheets.

| Work | Minutes |
|---|---|
| tt10887736 | 4 |
| tt1229164 | 1.5 |
| tt1311082 | 2 |
| tt2459792 | 1.5 |
| tt2475226 | 1.5 |
