# Feedback, rev-r1-b01

**tt0112173, judgements[74] (ID3, Ep 13): fixed.** By the table of sheet §4 a WK entry carries only to
its acts and bearers, not to what its poles cite. WK dropped from `entries`; MT-C1, MT-B3 and MT-D1 cite
the idea on their losing pole and still carry `contested`. Value and direction (1) unchanged.

**tt0285331, judgements[188] (PRSHO, Ep 6.20): fixed.** Only the WK (and MV-dignity's `other.cites`, which
carry nothing) cites it. Now `judged`, no entries, `carried_value: not_applicable`. Value `condemned`,
reason, evidence and direction (1) unchanged.

**tt0285331, judgements[189] (AUDR partner_of JACK, Ep 6.20): fixed.** Same cause. Now `judged`, with a
reason and evidence (actions 139, 140). Value `endorsed` unchanged; relations have no direction.

**tt11570202, derivation failed (TypeError): NOT fixed; the cause is in the facts, not the judgements.**
In `facts/facts-b07-c1/tt11570202.facts.json`, participant LU has a change of `narrative_role` whose
`value` is a list, `[{"unit": "Luna", "value": "protagonist"}]`, which the script cannot handle.
- The error stays whichever list of the judgements file is emptied (emptying `units` gives another failure).
- On a scratch copy of the run, with that `value` written `"protagonist"` (or the change removed), the
  unchanged judgements give 0 errors.

The facts are outside my folder, so I did not edit them. The judgements file here is an unchanged copy of the
input, with no `revision` list. Needed: correct that `value` in the facts, or make the script accept a value
per unit. Which form is right is for the fact coding's format to say; a plain string loses the unit "Luna"
(LU is also in "The lunar water infection").

**For the sheet:** §3 says a pole's `pole_cites` carry the pole's value, WK included; the WK row of §4 names
only acts and bearers. The three named-entry errors come from this difference.
