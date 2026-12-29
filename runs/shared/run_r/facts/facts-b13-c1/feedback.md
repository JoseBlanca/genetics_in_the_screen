# Feedback, facts-b13-c1

## (a) Rules that were unclear

- **A clinician's advice to his patient: `care` or `argue`?** A4 makes a course urged an `argue`, field `none`; "talking therapy" makes the course of treatment one `care`.
  - tt1156173: Cappelletti "tells her to stop shouting the truth and to act as an obedient, quiet Fascist woman so that he can release her in time": coded `care`, since `argue` would leave the film's only named psychiatrist with no psychiatric act.
  - tt1186818: Gold "advises against haste, and she walks out on his advice": coded `argue`, because the course of treatment already has its own `care`.
- **`practice_status` when the agent is `not_stated`.** The sheet says "an unnamed person is a human agent"; the validator warns that the slot is `not_applicable` with no human agent. I followed the sheet and left the warnings (tt1156173 actions 13 and 14; tt11833724 action 1).
- **`practice_status` of an escape from an asylum** (tt1156173 action 12). The sheet gives `not_applicable` to acts by someone who is no clinician and that carry out no practice; the validator refuses it on an act with a field. Coded `not_stated`.
- **`thin` for a serial episode.** "No resolution stated" is true of nearly every episode of a serial, however fully it is described. I took it literally: tt11833724 (12 actions) and tt12045640 (9 actions) are `thin`; so is tt1186818 (12 actions), whose ending no source tells.
- **A treatment declined for a reason of its own.** Diana "holds off her medication [...] to have a period of clarity and remember" (tt1256104 action 12). The declined act keeps the purpose of what is declined (`heal`), so her purpose (to know) appears only in the outcomes and the quote.
- **Hypnosis to recover a memory for an inquiry** (tt1256104 action 5): neither treatment nor experiment. Coded `discover`, with the subject as co-agent and `source`.
- **`access` for psychiatry.** The key asks whether it is done to people who cannot refuse, but also says that it describes the society and not one act. Coded `imposed` where only confinement is shown (tt1156173, tt11833724), `universal` elsewhere.
- **Consent to a DNA test of a dead body** (tt1256104 actions 4 and 10): coded `no_one`.

## (b) Values needed that the lists did not have

- `profession`: "shrink" (tt1186818, a critic's word) and "therapist" (tt1256104) both end as `therapist_not_stated`.
- `act`: nothing marks a threat that is not carried out (tt1156173 action 5, straitjacket and isolation); coded `damage` with no outcome, `failed`.
- `purpose`: nothing for silencing someone; `control` was the closest (tt1156173).

No `proposals` entries were written: the closest values served.

## (c) Where the sheet did not decide, ranked

1. tt1156173 action 4: who commits Dalser. The dossier says that it is not shown; the enrichment has only the general sentence about the fascist state. Coded the state and the asylum staff.
2. tt1156173 action 7: the psychiatrist's advice as `care`.
3. How far S1 (c) reaches when a treatment is mixed with a custody dispute or a police case: tt1186818 actions 10 to 12; tt1156173 action 3; tt1256104 actions 1, 8, 9, 11 and 13.
4. tt11833724 action 2: `agency: contested` for the crash, and actions 4 and 6 (assessing and treating in the same sessions) as two actions.
5. tt11833724 action 10: sedation after an outburst, `care` or an act done to subdue.
6. tt12045640: Yoon-gi's final report to Chairman Yeo left out, although it bears on whether the psychiatrist can be trusted.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

By the clock, from reading the dossier to the first complete validator run; the first includes some setup, and the final corrections and quote check took under a minute more for all five.

| Work | Minutes |
|---|---|
| tt1156173 Vincere | 2 |
| tt11833724 Too Close, Episode #1.1 | 1 |
| tt1186818 Paper Covers Rock | 1 |
| tt12045640 The World of the Married, Episode #1.9 | 1 |
| tt1256104 Memoriam | 1 |
