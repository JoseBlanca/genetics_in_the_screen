# Feedback, facts-b10-c1

## (a) Rules that were unclear
- **A practitioner who may be playing a part** (tt0990946, "The phone call and the credit suggest he is her husband ... no line says so outright"). The sheet has `substitute` for an occupied identity, but no rule for a role-play that both may know about. It touches the profession, the consent and the purpose of the treatment at once. `contested` is available for few slots.
- **False identity, true practice** (tt10887736, "says she lied about being Terry's therapist, that her name is not Jan"). When only the name and the referral are false, is the `profession` still `psychologist`, or `other` (impostor)? And is consent then always `deceived`? Coded psychologist, deceived.
- **A therapist who leaves a decision to the patient and later blames himself** (tt1039085, "he answered that only Yadin knew the answer"). It lies between a declined help (`care`, stopped), an ordinary turn of the therapy, and `by_omission`.
- **Contact between therapist and patient outside a session** (tt1039085, going together to a funeral). It is not clear when it belongs to `psychological`.
- **A GP who diagnoses a depression** (tt1052344, Dr. Goëborg). By profession `medical`; by object `psychiatric`. The table for fields of the mind does not name general practitioners.
- **A case told by a character** (tt1039085, the bus phobia). Told as a parallel: coded as backstory with its own actions, though it touches nobody in the story and has no date.
- **`practice_status` for a `substitute` or a `discover` about who a practitioner is.** §5.5 reads as `not_applicable` (no practice carried out), but the validator asks for a value; `not_stated` written (tt0990946 action 1, tt10887736 actions 4 and 12).

## (b) Values needed and not in the lists
- `purpose`: something for mending a relation (couple counselling); `bond` used (tt10147266).
- `technique_mind`: a psychologist's company or support outside a session; `other` used (tt1039085).
- An agentless recovery (tt1052344, "He conducts the fourth movement again and is cured"): coded as `care` with agent `none`, which reads oddly. There is no act for a spontaneous cure to mirror the illness as `damage` with agent `none`.

## (c) Where the sheet did not decide, ranked
1. tt10887736: what is real. The being may be a spirit or a voice in Ally's head, and Jan may be one of its forms. This decides the agents of actions 2, 8 and 16 and Jan's `kind`.
2. tt0990946: treatment, imposture or couple's game (actions 1, 2, 6).
3. tt1039085: Reuven's not stopping Yadin as a declined `care` (action 4).
4. tt1052344: whether treatment works at all. The idea "depression can be cured by treatment" is `borne_out: no`, but `mixed` is defensible; no cause of the cure is given.
5. tt1052344: drugs and shock by doctors of unstated profession, coded `psychiatric` following the settled fields.
6. tt10147266: the IVF offer is only a `mention`, coded because it leads to the session (S1 c).

## (d) Units too thin to code
None of the works is coded in units. In tt0990946 two of the three pieces ("Come In, Number One", "This Situation") have no act of a field that moves them, and were left out. tt1039085 is `coding_basis: thin`: rough, unlabelled dialogue and no stated ending.

## (e) Minutes per work
Timed only as a whole: about 5 minutes for the five works (19:10 to 19:15), so about 1 minute each. The works overlapped: from the second on, each dossier was opened while the previous coding was being checked. Each `central_conflict` was written before its work was coded, and none was changed.
