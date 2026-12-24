# Feedback, judgements-b01-c1

## (a) The sheet

- **§9, practitioner, beings that change themselves** (tt0099700): "applying a product of genetics to a living being counts", but the gremlins drink the serums in mischief. I recorded only the Brain Gremlin, who applies the "genetic sun block" to another gremlin. The sheet could say whether taking a product oneself makes a practitioner.
- **§10, `weighs_people_first`, "harm to animals only"** (tt0099700): Gizmo is `kind: animal` but `mind: person`, and his captivity is an MV-dignity. I coded `no`. The rule should say whether `kind` or `mind` decides.
- **§6 "Also judged", "clearly"**: how many optional elements to list is a matter of taste, and will lower agreement on which elements are listed (tt0101591 actions 1, 8, 11, 13; tt0224759 actions 8, 10; tt0196764 action 7).
- **§9 D5, acts against makers with an unstated purpose** (tt0101591 action 17, Holt's captivity; tt0196764 action 5, the wife's killing): "the coded `purpose` decides", but it is `not_stated`. I read both as keeping the programme going (`1`); `0` is defensible.
- **§9, defeating the regime that runs a programme** (tt0196764 action 15): the purpose is `protect` and nothing says that the experiments stop. I gave `-1`, because the question of §9 names "a genetic regime and the people who practise them".
- **§9, a remedy for a flaw of the making** (tt0101591 action 19): an antidote taken from an engineered being, not said to act on genes. I gave `0` (D2), against "a genetic cure" (`1`).
- **§5/§8, after a redeemed maker's turn** (tt0101591, Holt): §14.3 says a maker whose work brings disaster is never `endorsed`, while J4 asks for the value after the turn. I took the first as covering only the starting value, and gave `endorsed` after action 15.
- **§7, `fate_earned` for good luck** (tt0819018): the couple turn out not to be carriers. Coded `no` (luck), with `fate_just: yes`.
- **§7, an ending that is the hero's own choice after a wrong done to him** (tt0224759, Hijikata): `no`/`no`, unsure.

## (b) The scientist descriptions

- Three to six sentences fit Catheter, Splice O' Life, Holt, Okra, Doogie, the Sodality and its scientists.
- Thin: Martin and Lewis (tt0099700), told apart only by one subtitle label; the Genetics Research Clinic and the two governments (tt0224759), never seen at work; Lothos (tt0196764); the Nukamama Corporation (tt0101591).
- Dr. Shapira (tt0819018) is one mention; the three sentences mostly say what is missing.
- The Doctor in tt0224759 is in the enrichment but not in the facts, so has no record.
- Casper (tt0099700), Catheter's third assistant, is not in the facts either.

## (c) The facts and the conflicts

- tt0224759: Sanae and Inoue, killed by action 7, have no `story_end`. Fates given.
- tt0196764: Jacob's wife, killed by action 5, has no `story_end`. Fate given.
- tt0196764: Lothos is a violator of MV-dignity for ordering the experiments, but is not an `instigator` of actions 1, 2 or 4.
- tt0099700: the electrical gremlin has no ending in the sources, so no fate.
- tt0101591: action 14 has no harm outcome because it is stopped, so the dean's central crime falls outside the minimum set (an entry covers it).
- No override and no clash in the five works.

## (d) Minutes per work

The five works were read and coded together, not timed one by one: about 5 minutes in all, so about 1 per work (an average, not a measurement). I read the instructions, all dossiers, enrichments, facts and conflicts first and then wrote all the decisions in one script (`scratch/build.py`), instead of finishing each work before opening the next. Four of the five fact codings were read through a compact view that leaves out the fields with default values (`scratch/view.py`). The script also recomputes the carried values and the minimum set, and both agree with what I recorded. `codify.py check` was run once for all five files and reports no problems.
