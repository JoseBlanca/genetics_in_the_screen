# Feedback, judgements-b11-adj

21 disagreements in five works: 10 directions, 6 fates, 3 judgements, 2 scientist fields. None on `portrayal` or `intervention_outcome`. Dark Medicine had none.

## Disagreements that recur, and their cause

1. **Direction of an act that touches a genetic product or its people for a mixed or unstated end** (7 of the 10: *Mega Piranha* 9, 12; *Errors* 10, 19; *Resident Evil* 6, 10, 13). Causes:
   - D5 ("ask what it is for") and D6 (a fight, an act on a made being) both fit, and D5 has no answer when the coded `purpose` is `not_stated`. One analyst inferred control of a product, the other gave `0`.
   - D7's "using a made or selected person as a means" competes with D6's "a fight its making plays no part in" when the soldiers are clones.
   - D5 does not say how to read an act with two purposes, one genetic and one not (`contain` and `know`; `weapon` and a rescue).
   - A condemned act aimed at the products (Diaz's bombing) was given `0` because the film does not mean it as a view of genetics. §9 says the direction is not whether the act is good, but the examples are all of heroes.
2. **`entries` of a fate** (4 of the 6). §7 asks for the entries in which the participant is violator, victim or bearer "and which bears on this ending". "Bears on" was read narrowly (causes the ending act) and widely (any trouble the participant went through). One analyst also named an entry in which the participant has no place.
3. **Fate of a maker killed by the product** (*Mega Piranha*, Higgins). §7's own near miss points to `earned: yes`, while "being a victim points to `earned: no`" points the other way when someone else let the product loose.
4. **An ending the facts leave open** (*Resident Evil*, Rain: dragged under, threatens to return). §7 allows an act that "plainly ends the story", but does not say whether a defeat with a threat to return is one.
5. **A director as practitioner** (*Errors*, Mead: one missing direction and two scientist fields). §9 says "carries out, orders or pays for"; a head who backs the work and keeps the maker on it is not named.
6. **Presence of an action judgement.** One analyst missed a nonvolitional transmission that the minimum set covers (§6); one added a riot that harms only its own agents.

## Changes that would prevent them

- D5: "When the purpose is `not_stated`, give `0` unless the dossier or the enrichment states a genetic end. With two purposes, the genetic one decides only if the act would not have been done without it."
- D6: "Made soldiers in a fight: `0`; the use of them as means is judged in the act that makes or deploys them."
- D5, a near miss: "a villain's reckless attack on the made creatures, aimed at destroying them: `-1`, `condemned`".
- §7, `entries`: "only entries whose `acts` include the ending action or one of the acts that caused it, and in which the participant is violator, victim or bearer". For a violator or bearer whose reward is at stake, the entry that judges what is rewarded.
- §7: "A maker killed by the product: `earned: yes`, even if another person let it loose; whether the work mourns the maker goes in `fate_just`."
- §7: "A defeat with a threat to return is no ending when the facts give no `story_end`."
- §9: add "directs or backs the work, or keeps the maker on it" to the practitioner definition, or exclude it expressly.
- §6, minimum set: "a harm by natural transmission counts too (`unmarked`, direction `0`); a harm only to the agent itself does not".

## Checks

The reference check in `scratch/build.py` passes, and `codify.py check` reports 0 files with problems.

## Time

Not timed per work. The clock shows about two minutes between the first helper file and the final check, for the five works together.
