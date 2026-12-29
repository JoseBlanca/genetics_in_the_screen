# Feedback, facts-b16-c1

## (a) Rules that were unclear
- **Acts done in psychosis** (tt3089978, action 7: "it bled, she thought Johannes would be angry and went on"). The agency key gives `intentional`, but nothing says how to code the foresight of someone whose illness drives the act. Left `not_stated`.
- **Acts of a possessed person** (tt3461252: "a demon, Nael, takes over the husband's body"). One participant per will (S6) gives two participants, but not which of them acts when the dossier writes only "Sherif".
- **Healing a patient by magic, done by their psychiatrist** (tt3461252, "Yehia puts the shirt on Sherif and the demon is driven out"). Magic is in no field, although a quack's treatment is. Coded `none`.
- **Declined treatment keeps its purpose** (tt3089978, "Signe stops her lithium in order to become pregnant"). The real purpose, `reproduce`, can only be seen in an outcome.
- **A lay person who harms through prescribed drugs** (tt3970874, "drugs, so easy to prescribe"). The rule on a false prescription does not say whether the culprit must be a clinician. Coded `medical`. The sheet says an attack by someone who is no clinician has `practice_status` `not_applicable`, but the validator rejects that on an act of a field; `established` written.
- **`practice_status` with an unnamed agent**: the sheet says an unnamed person is a human agent; the validator warns when `agents` is `not_stated` (tt3089978 action 2, tt3461252 action 15). Left as the sheet says.
- **Stance on a `reveal`** whose topic is knowledge: the validator wants `not_applicable` written, while the format lists it among the defaults.
- **A death that is a late outcome of a treatment** (tt4459156, "killed by the medication she had been forced to take", by the reviewer only). `story_end` then points to a treatment early in the story. G4 does not say whether a plot fact given only by a critic counts.

## (b) Values needed and not on the lists
- A `profession` for a clinician whose specialty is not stated and who is not shown treating patients (Dr. Wells, tt4459156): `therapist_not_stated` used.
- No other value was missing; no `proposals` entry was written.

## (c) Where the sheet did not decide, ranked
1. Agent of acts done under psychosis or possession (tt3089978, tt3461252).
2. `regime` when routine confinement and a secret abuse stand side by side in one field (tt3832126: `clandestine`).
3. `access` for psychiatry with involuntary commitment: `imposed` in tt4459156, whose story is about it; `universal` in the others.
4. Whether a contested claim about a field's practice is an `idea` or a `practice` (tt4459156: `idea`).
5. A penalty announced in the last scene but not shown (tt3832126, drugs and shock for life): kept as techniques of the `confine`.

## (d) Units too thin to code
None: no work is in units. tt3970874 is `coding_basis: thin` (its ending is told by no source).

## (e) Minutes per work
From the clock, reading of the sheets not included, rounded: tt3089978 2; tt3461252 2; tt3832126 1; tt3970874 1; tt4459156 1.
