# Feedback, facts-b09-c1

## (a) Rules that were unclear
- **Declining a study of nature** (tt0311113, "Aubrey sails at once, breaking the promise"). §5.2 speaks of a declined test, treatment or help. I coded a `discover`, `stopped`, with the captain as agent (actions 6, 19). The validator then asks for a `profession` for him, though he studies nothing; `other` puts him among those who study nature.
- **Killing animals to contain an epidemic** (tt0310851, "had the bats poisoned by coating captured ones with toxin"). The act is a `damage` to bats and the field `medical`; the sheet does not say whether using animals as carriers of poison is also `nature_study`.
- **Trying to catch an animal and failing** (tt0313300, tt0329485): `use` failed, or `discover`? Catching is `use`, looking for is `discover`; a hunt is both.
- **Amateur collecting with no stated wish to know** (tt0329485, "a passionate butterfly collector"): purpose `acquire`; fits the field only through "collecting".
- **A hunt granted as a wish** (tt0313300): near the exclusion "only to please somebody", but it is the film's central act of the field.
- **Consequences of a plot step from the field** (murders in tt0310851, tt0339291; the rescue and arrest in tt0329485): counting "one `caused_by` step" depends on how finely the earlier steps are cut.
- **Wounds read by a detective** (tt0310851): the sheet gives it to `nature_study`; Holmes and Watson then need a naturalist's `profession` (`other`).

## (b) Values needed and not in the lists
- An act for a recovery nobody brings about (tt0313300, "against all odds, my tumor disappeared"): coded `care`, agent `none`.
- `practice_status` for a known but exceptional act (tt0311113, the surgeon operating on himself): coded `new`.
- A `profession` for the agent of a declined study who does not study nature.

## (c) Where the sheet did not decide, ranked
1. How far the thread runs into a murder or rescue plot that starts from an act of the field (tt0310851, tt0329485, tt0339291).
2. Who is the agent, and with what act, when an authority refuses a naturalist the time to study (tt0311113).
3. `use` or `discover` for an unsuccessful hunt for an animal (tt0313300, tt0329485).
4. Whether the release of the specimen sought is an act of `nature_study` (tt0313300 action 12, tt0329485 action 15): coded yes in both.
5. Whether a sham verdict on a body is `nature_study` (tt0339291 action 8): coded yes, as a `conceal`.

## (d) Units too thin to code
None: no work in units.

## (e) Minutes per work
Wall-clock minutes from the system clock, approximate.

| Work | Minutes |
|---|---|
| tt0310851 | 2 (reading of the dossier not timed) |
| tt0311113 | 1.5 |
| tt0313300 | 1 |
| tt0329485 | 1.5 |
| tt0339291 | 1 |
