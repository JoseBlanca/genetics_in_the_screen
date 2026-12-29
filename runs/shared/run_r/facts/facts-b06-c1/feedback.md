# Feedback, facts-b06-c1

## (a) Rules that were unclear
- **Time loops (G6, `order`, `backstory`).** tt0114746: "In 2035, humanity lives underground after a virus killed 99% of the population" is the cause of the mission, but the release is also the film's last event ("Peters boards the plane carrying the virus"). I coded the plague as backstory (action 2) and the release last (action 22).
- **A treatment ended by the clinician.** tt0105811: "Ann proposes that they review their work together; Eve takes this as being jilted." Treatment declined (`care`, stopped) or bond broken (`reject`)? Coded `care`.
- **Consent when doctor and patient both decline.** tt0112883: "Showalter presses for medication; Mickler holds it back", after the patient had refused the pills. The rule asks for the consent the patient had given; there was none. Coded `not_stated`.
- **A superior's order refused.** Same passage: is it `defies: ban` ("employer")? I took it so.
- **A treatment turned against the patient.** tt0106655: "Treats Damini with shocks that another character says are arranged to make her insane"; the doctor's own aim is not stated. Coded `damage`.
- **A false claim of insanity by a lawyer.** tt0106655: "says she loses her mind at the sight of colours". Coded `conceal`, field `none`.
- **`practice_status` when the maker is unnamed.** tt0114746, action 1: the sheet says that an unnamed person is a human agent; the validator warns that there is no human agent. I kept `not_stated`.
- **Research by a means of no field.** tt0114746: time travel used to find a virus for a cure; coded `medical_research`, technique_care `other`.

## (b) Values missing from the lists
- `purpose`: nothing for making someone fit for war (tt0120001, action 14: `labour`).
- `claim`: nothing for an idea outside the fields (the declaration against the war, tt0120001); listed as `knowledge`.
- `story_end`, `fate`: nothing for a return to duty or to danger (Sassoon: `freedom`).

No `proposals` entry was written for these in the files: a close value existed each time.

## (c) Where the sheet did not decide, ranked
1. Order in a time loop (tt0114746).
2. `care` or `damage` for forced or arranged shock treatment (tt0106655 action 4; tt0120001 action 10).
3. `access` for psychiatry: `universal` or `imposed` when the law allows forced treatment (tt0112883 `universal`; tt0106655, tt0114746 and tt0120001 `imposed`).
4. The field when the files say "mind, not stated" and the settled fields leave it out (tt0105811, Leo; tt0120001, Yealland).
5. How much of a crime plot around a treatment is on the thread (tt0105811).

## (d) Units too thin to code
None: no series in the batch.

## (e) Minutes per work (approximate, from clock readings between works)
- tt0105811: 1.5, plus about 1 of corrections
- tt0106655: 1
- tt0112883: 1.5
- tt0114746: 2
- tt0120001: 1.5
