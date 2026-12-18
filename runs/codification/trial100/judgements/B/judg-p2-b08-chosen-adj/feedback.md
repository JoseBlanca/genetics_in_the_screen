# Feedback: judg-p2-b08-chosen-adj

30 disagreements settled over 5 works. The two analysts agreed on every portrayal (neutral, negative,
mixed, neutral, negative) and on every `intervention_outcome` but one. Most disagreements had no
effect on the count: an element is listed or not, at `unmarked` or with direction 0.

## Recurring disagreements, causes and fixes

1. **Optional elements judged by one analyst only (12 elements, 5 works).** Analyst 2 also judged
   pathogen acts (tt1174954 act 5, tt3570210 act 3), a crystal's effect (tt3570210 act 8), a natural
   birth (tt1256105 act 1), minor characters' argues and reveals (tt0825346 acts 2 and 3, tt1185876
   acts 4 and 7, tt1256105 acts 3 and 7) and a comic beat (tt1185876 act 10). Analyst 1 also judged a
   supporting senator (tt1174954 DA). *Cause:* §6 "Usually worth judging (guidance, not a closed list)"
   and J6 "or does its judgement matter to the work's perspective". *Fix:* add to §6: "Do not judge
   acts that D2 sends to 0 (a pathogen's or a product's acts, change with no agent) unless an entry
   cites them. Do not judge a minor or supporting character's argue or reveal unless an entry carries a
   value to it." That would also have settled analyst 1's doubt about tt0825346's AC-H1 pole acts.

2. **Minimum set and harm to oneself (2 cases).** tt1174954 act 11 (Curtis injects himself) and
   tt3570210 act 9 (Reinold stops his serum). *Cause:* §6 says "a harm outcome for another
   participant", but analyst 1 counted the agent's harm to himself. *Fix:* add "(harm the agent does
   to itself does not count)".

3. **Fates for deaths or rescues with no `story_end` in the facts (3 cases: GG, CAP, SQ).** Each
   analyst recorded some and missed others. *Cause:* §7 allows a "plainly ending" act but gives no
   sweep to find them. *Fix:* add to §7: "Check every patient with a `life` harm, or a `liberty` change
   that ends its part, and record a fate for each."

4. **`expertise` as a list (4 cases).** The facts give `["scientist", "authority"]`. Analyst 1 joined
   the items and analyst 2 kept the first. *Cause:* the format (§2) says "as in the fact coding" but
   types the field as a string. *Fix:* make `expertise` a list in the format, or say "joined with ', '".

5. **Who is a practitioner for a direction (2 cases).** One analyst gave a direction to Fulcrum
   (tt1185876), a violator by the entry with no coded act. The other left Kelly (tt3570210) without
   one, although both analysts listed him among the scientists as the agent of a biologic act.
   *Cause:* §9 defines practitioners by acts, but neither the `scientists` list nor an entry's
   violators is tied to that definition. *Fix:* "A participant in your `scientists` list as agent or
   instigator of a genetic act gets a direction; a violator with no coded genetic act or
   instigation does not."

6. **Purpose inferred for killings (tt1174954 act 20).** *Cause:* D5 "ask what it is for" does not
   say what to do when the facts give `purpose: not_stated`. *Fix:* "When the facts give no purpose,
   answer from the purpose coded. If none is coded, use 0 and add a doubt. Do not infer a purpose to
   protect a programme."

7. **A violator the work pities (tt1174954 Curtis).** One analyst carried `condemned` and added a
   change. The other judged `contested` with no change. *Cause:* J4 is triggered by "the work endorses
   other acts of theirs", but the analysts read it as only about `redeemed`. *Fix:* add a near miss to
   §5 or J4: "a defeated violator who has one endorsed act (a lucid warning): judged `condemned` over the
   violating act, with a change to `contested` after the endorsed act".

8. **Natural transmission and `intervention_outcome` (tt1256105).** *Cause:* §10 keeps
   `not_applicable` for "no genetic action", while analyst 2 read it as "no genetic intervention".
   *Fix:* "a natural genetic action only (inheritance, mutation): `neutral` unless the work lays
   harm or benefit at its door".

Two value disagreements were genuine judgement calls that the sheet cannot remove: tt3570210 act 13
(an argue that joins the work's own premise to a madman's vengeance) and act 6 (a cure the film
later doubts).

## Minutes per work

- tt0825346: 6
- tt1174954: 11
- tt1185876: 5
- tt1256105: 5
- tt3570210: 7
