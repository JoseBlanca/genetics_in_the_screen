# Feedback: fact-p2-b24-c1

Work: tt14444722 *Nemesis* (2021). Coded in two units: arc "GE10.6" and episode "Salmon" (ep. 5).

## (a) Rules that were unclear

1. **S10 (`transmit` intentional when the parents knew the risk)**: Kan Yōko → Tomomi (HSCM). The dossier says Kan Yōko was diagnosed with a "hereditary cerebral degeneration" in high school, and she became a genetic engineer before Tomomi was born. But it never shows her deciding to have a child despite the risk. The rule doesn't say whether knowing the disease was hereditary is enough for `intentional`. I coded `intentional`/`foreseen` and wrote a doubt.
2. **Agent of an accident during a pursuit** (the 2002 crash): "fleeing a black car, Hajime crashed"; also "Hajime swerves to avoid a small animal". The pursuers are never named. The hard-case row on accidents (an intentional act with an unforeseen outcome) assumes the agent of the act is known. I coded the Kan Lab as agent, because Kurita "renamed his agency Nemesis to avenge Mizuho and Meiko".
3. **`stance` on `reveal`**: the validator demands it be written even when the topic is a knowledge participant. The sheet says "else `not_applicable`", which suggests it is a default. Either make the default explicit in facts_format, or drop the requirement.
4. **Product outcomes on a `transmit`** (validator warning): Tomomi inherits HSCM and is shown dying of it. I kept valence `harm` ("shown suffered"), but the validator still warns.
5. **`expression` when the designed trait shows but an undesigned one appears too** (Anna: healthy, plus genius from a "limiter" removed). Neither `as_predicted` nor `partly` clearly covers this. I coded `partly`.

## (b) Values needed and not on the lists

- `trait`: **growth / yield** (Salmon: "much fatter fish in a shorter time"). I coded `appearance` and filed a proposal.
- `affiliation`: a small private firm's employees (the detective agency). I coded `independent`.
- `decided_by`: "the complexity of the body / polygenic causation" (Hajime: "Humans are not the simple machines you think they are"). I used `not_stated`.
- `relation`: no value for an employee or partner of a non-genetic firm, outside a coded order chain. I coded nothing (Kurita–Kazama).

## (c) Where the sheet did not decide, ranked

1. The action target (S8) for a 10-episode serial with heavy backstory: the arc came to 25 actions against a target of 15, even after merges. The never-drop items take up most of the budget.
2. How to place merges in captivity climaxes: abduction, necklace seizure, coerced passcode, oxygen drain and self-destruct. Different acts by overlapping agents with one purpose (get the data).
3. Whether a consequence shown only as an end state (Tomomi "in police custody receiving HSCM treatment", with no arrest shown) gets an action with agent `not_stated` just to carry `story_end`.
4. Whether a scientist-adjacent student (Tomomi analyses the data, with no lab work shown) is `scientist` or `lay`.

## (d) Units too thin to code

None. Episodes 1, 2, 3, 4 and 6 carry the arc only as setting. Their facts are folded into the arc (the necklace, Kan Yōko's tape and the HSCM diagnosis, Meiko's origin). The Kan Yōko–Kazuo recruitment (ep. 5) is not genetic and was not coded.

## (e) Minutes

tt14444722: about 30 minutes, reading included.
