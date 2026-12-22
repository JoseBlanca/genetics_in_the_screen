# Feedback, conflicts-b04-adj

The analysts found the same conflicts almost everywhere: 22 entries kept (one with its code
in dispute) and one, found by a single analyst, dropped. Of the 50 disagreements, 26 are about what to cite (`evidence` 14,
`cited` 12) and 15 about who and which acts (`participants` 8, `acts` 7).

| Recurring disagreement | Cause in the sheet | Change that would prevent it |
|---|---|---|
| **Quote or no quote** (Dune, Kindred, G.I. Joe, Airwolf): a line already in the fact coding quoted again | §8 allows a quote "only where the facts do not show it", but not that `evidence` and `evidence_extra` of an action count as the facts | Say so: "a line already in an action's `evidence` or `evidence_extra` is not quoted" |
| **Which actions go in `evidence`** (all works) | §8 sets no minimum or limit: some list the act and its end, others also causes, revelations and context | "List the acts, the actions that show the harm, and the one that decides the answer or outcome; nothing else" |
| **`pole_cites` and `cites`** (all works) | §7 names the slots and gives no rule for filling them; one analyst cites the topics of the acts, the other not | "Cite the abstract ids that are topics of the cited acts, and the relation the wrong or the claim rests on; else `[]`" |
| **Acts beyond the core wrong** (the vaccine in Airwolf; the four earlier hybrids in *The Kindred*; the test of Paul in *Dune*) | §7 `acts` ("the acts the violators do") does not say whether enabling or earlier acts count | "Only acts that harm, threaten, or are a step kept inside the wrong by K7; enabling acts go in `evidence`" |
| **Victims: only the main target, or everyone** (the other duplicates; G.I. Joe robbed) | §7 says "everyone", yet analysts stop at the figure with scenes | Add: "a group sharing the main victim's harm is listed with them" |
| **Backstory agents as bearers** (the Bene Gesserit in AC-H1) | §7 asks for a scene; it does not mention backstory | "An agent seen only in backstory is not a bearer" |
| **Several goods on a pole** (*Dune*, MT-D1) | §7 allows `+`; the limit (one good unless the other has a scene of its own) is in §6.1, far away | Repeat the limit in the `value` row of §7 |

Single cases worth a rule:

- **Taking a discovery by threat** (*The Kindred*, Lloyd): MV-possession or MV-welfare. K7 keeps a
  step inside the wrong it serves, but excepts "a life put in danger", so an armed theft can be read
  both ways. Suggested row in §6.2: "taking what another made, threat included → MV-possession; a
  separate MV-welfare only if the danger has a scene of its own".
- **Concealed parentage told in one line** (*Dune*): K7 lets in a harm "only mentioned" when a
  violation is already present, while §3 excludes "a misdeed in one line or a harm no one weighs".
  I followed §3. Suggestion: K7's exception needs someone
  in the work to call it a harm.
- **Conflicts whose victim or act is missing from the fact coding** (*Resurrection of the Daleks*: the
  High Council, the target of the duplicates, is not a participant; Lytton's shootings have no
  action). Rule needed: raise a doubt, cite no substitute act.
- **`claimed_good` of an ambitious scientist** (knowledge or esteem): say whether `purpose`
  or `motive` decides. I followed the purpose.

Time: about 2 minutes in all, under 1 per work.
