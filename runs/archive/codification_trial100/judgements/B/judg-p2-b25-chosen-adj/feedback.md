# Feedback: judg-p2-b25-chosen-adj

One work: tt14169960, *All of Us Are Dead*, about 25 minutes.

The analysts agreed on most of it: every carried value, the overrides of 24, 30 and NR, BC's
judged `condemned` under J4, the clash judgements on KN, 34 of 40 directions, all fate_earned
values, `intervention_outcome` and `portrayal` (both `negative`). I settled 24 disagreements:
9 judgements, 4 directions, 2 fates, 2 changes and 7 scientist fields (counting descriptions).

## Recurring disagreements and their causes

1. **`contested` against `unmarked` or `endorsed` when the work shows pathos or a loss** (acts 6,
   29; ID2; the relation MR works_under SM). One analyst read "honoured, but also a loss" or "two
   faces" as `contested`; the other read the same as `endorsed` or `unmarked`. Sheet §6 defines
   `contested` as "clearly presents both sides", but it does not say that a cost shown, or pathos,
   is not a second side. §5's last override row ("cost shown") and `remainder` hint at it, but
   only for carried values.
   *Change:* add to §6: "A loss or cost shown, or sympathy for the agent, is not a second side:
   `contested` needs the work to give weight to the case against the element itself."

2. **Directions of containment acts** (quarantine 11, 12 against the bombing 28 and the reveals 16
   and 26). D5 (`-1`: "ends … defeats it") and D5b (`0`: "a response to a genetic act's
   consequences") both fit acts done "to contain" a made virus. Both analysts coded 15
   (quarantine) `0` and 28 (burning the hosts) `-1`, but they split on a quarantine done by the
   maker himself.
   *Change:* add a row to the appendix: "containing a made agent's spread (quarantine, sealing a
   city) `0` by D5b; destroying the agent or its hosts to end the threat `-1`; the maker's own
   containment is no exception."

3. **Harm done by a lay person using a made agent** (act 14, NY). Appendix C makes "harm with a
   virus" a genetic act, while D5 and the "another end" row give `0` to an act that only touches a
   product on the way to another end. One analyst read Na-yeon's spiteful infection as the second.
   *Change:* in §9, after D5: "A deliberate infection or deployment of a made agent is a genetic
   act (appendix C), not a touch on the way, whatever its aim."

4. **`expertise` written as one value** (BC, MR, KD). The fact coding gives lists (`scientist`,
   `clinician`); one analyst kept only the first. §10 says "as the fact coding gives it", but
   the format shows a string.
   *Change:* make `expertise` a list in `judgements_format.md`, copied from the facts.

5. **`turn_after` against the judgement change** (BC 7 against 17; NY 22 against `none`). The
   analysts mixed up two moments: when the scientist repents (the facts' attitude change, the
   MV's `redeemed`) and when the work's judgement of the person turns (the `changes` record).
   §10 and §8 do not say whether the two must coincide, and §10 does not say what to write when
   the repentance is not a coded act.
   *Change:* in §10: "`turn_after` is the first act of repentance (the facts' attitude change when
   there is one); it may differ from the `after` of a `changes` record. If the repentance is not
   coded, use the last coded act before it in story time, as in §8, never `none` for a
   `redeemed` violator."

6. **Optional items one analyst adds** (JS, BC genetic_parent_of JS). §6's "usually worth judging"
   list invites extra judgements that then count as disagreements.
   *Change:* tell analysts that items outside the minimum set and the J6 practitioners are
   optional and are dropped on adjudication unless an entry or a direction needs them, or list
   them in a separate `optional` block that agreement does not compare.

7. **After a redemption** (NY: changed to `endorsed` or `contested`; fate_just `no` or
   `unmarked`). §8 does not say what value a redeemed violator usually takes after the turn.
   *Change:* add to §8: "a violator the entry marks `redeemed` usually changes to `endorsed`
   unless the work keeps the earlier wrong in view after the turn; a death after redemption
   usually has `fate_just: no`."

## Other points

- BC under J4 against the two MT-B3 entries that carry him `endorsed`: both analysts handled it
  the same way (judged, no clash), and both raised a doubt. J4 should say that redemption takes
  precedence over the other entries' carried values, and that this is not a clash.
