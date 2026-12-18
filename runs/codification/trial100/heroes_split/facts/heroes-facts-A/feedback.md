# Feedback, heroes-facts-A (tt0813715, unit "Chandra's list")

## (a) Rules that were unclear
1. **A shown future that is then averted** (S1E20 "Five Years Gone"). The sheet has no rule for coding a future timeline: "story-world order" (G6) assumes a single timeline. Passage: "On television the President announces "a treatment, a method to reverse the genetic code", with clinics to open next month across the world [dialogue]." I coded it as ordinary actions placed last.
2. **Taking another's ability by killing** (Sylar). One act both kills the victim and, by the dossier's framing, changes the taker's DNA: "I think the infusion of so many alterations to your DNA has corrupted your mind." The act key names the act by the change in "the patient", but here two patients change in different ways (genome vs life). I chose `modify` with the victim as `source`.
3. **Declined help with the decliner as agent and patient** (Peter refusing Mohinder's study, "I don't have time to be your guinea pig"): what consent to give the decliner is not said; the validator accepted `not_applicable`.
4. **`expression` on a nonvolitional `transmit`** when no one predicted anything: the slot asks about the agent's design or prediction, which does not exist here.
5. **`after` on trait changes**: "the order of the last action before it" vs the action that causes it was ambiguous when the change follows directly from one action.

## (b) Values needed and not in the lists
- A `consent` value for a patient who refuses an act that therefore does not happen (`refused`).
- A marker for actions in an averted or alternative timeline (e.g. `timeline: shown_future`).
- An `affiliation` for a secret organisation that is neither corporation nor state (the Company): `covert` or `secret_organisation`.

## (c) Where the sheet did not decide, ranked
1. Whether and how to code the S1E20 future (8 actions rest on it).
2. Sylar's acquisitions: one `modify` vs `damage` + `modify` (affects the count of genetic acts and the victims' place).
3. The per-unit target: 22 episodes of genetic action against a target of 15 actions per unit; I coded 56 and merged minor steps.
4. Whether the Company's abductions and study (known only from passing lines: "vivisection", neck tags) are one `use` on a population or several acts.
5. Whether the hereditary side-thread of Claire's parentage and Arthur Petrelli's heritable depression and ability belongs to this unit (I coded it: it is in Volume One and the arc's episodes).

## (e) Minutes
About 12 minutes of wall-clock time (11:27 to 11:39 by the system clock): reading about 5, coding and validation about 7.
