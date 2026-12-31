# Feedback of facts-b18-c1

Work: tt0131613, Teenage Mutant Ninja Turtles (30 units, 249 actions, 121 participants, 36 relations).

## (a) Rules that were unclear

- **Technique of a cure or reversal.** The retro-mutagen ray ("a device which undoes mutations", tt0767600), the anti-mutagen (tt0767582, tt0767620) and the de-mutation ray (tt0793275) undo a genetic change. The sheet does not say whether they take the technique of the change. I used `mutagenesis` for those made with or against mutagen.
- **`hybrid` for beings changed by the mutagen.** "It caused whoever touched it to take on the form of whatever animal they had most recently been in contact with" (tt0767631) speaks of form, not genome. I coded `no`, and `yes` only where the story says fused, crossed, half-and-half or hybrid (Baxter, Bugman, Ray, Lesseau's animals, Cobrato, Mondo Gecko).
- **Order in a work in units.** "`order` runs on across units" can mean unit after unit or one chronology. I used one chronology, so units interleave.
- **Time travel.** Titanus made his first army in 2066 (tt0823105), before the arc in his own life and after it in the calendar. I coded it as backstory, before the arc.
- **Genetic marker on a non-genetic device aimed at mutants.** The neuro-scrambler that affects only mutants (tt0767605) and Howard's cuffs (tt0809810): I coded `by_heredity: yes`, technique `none`.
- **Accidents by a third party.** The stray cat that starts the transporter (tt0767616): `nonvolitional`, but the cat is no parent or pathogen, the two examples the sheet gives.
- **Repeated uncontrolled changes** (the Turtles' second stage, seasons 9 and 10): one agentless `modify`, with the later loss of wits as a dated outcome.

## (b) Values needed that the lists did not have

- `technique`: a value for reversing a genetic change (proposal `reversal`).
- `purpose`: a value for wanting another form of life in order to live as others do (proposal `belong`; Michelangelo's cookie, tt0767620).
- `story_end.fate`: nothing for a being restored to its former form; `transformation` was used.
- `origin`: nothing marks a being changed and then restored; it stays `altered`, as the sheet says.

## (c) Places where the sheet did not decide, ranked

1. Whether changes by machines without mutagen or any genetic word are genetic: Baxter's disintegrator, April and the cat, the animalizer ray, the mutator laser. All coded `modify`, technique `unexplained`.
2. The technique of cures and reversals (see a).
3. `hybrid` for the mutants of the series (see a).
4. The ice creature (tt0782625): `create` of one being or `modify` of billions of microorganisms.
5. Shredder made a baby by the pool (tt0764613): `modify` by mutagen, although being grown faster does not count as altered.
6. The end of Donatello's clones (tt0782611): the clone runs the machine, tricked by Donatello; only he is coded as agent.
7. Carter's end (tt0793276): he leaves to be cured and the cure is not shown; coded `gain`, success `unresolved`.

## (d) Units too thin to code

None. The thinnest evidence is Ep 6.13 "Snakes Alive!" (tt0822270), which has no dialogue: how the venom changed Cobrato, and whether it was an accident or an experiment, differ between its sources. Ep 5.19 ends on a cliffhanger; its ending is taken from the account of part 2 in its own dossier.

## (e) Minutes per work

- tt0131613: about 25 minutes, reading included.

## Method note

The coding was written in a compact notation in `scratch/` (`acts1.py`, `acts2.py`, `people.py`, `extra.py`) and built with `scratch/build.py`, which also checks that every quote is found in the dossiers (citation marks, spacing and capitals ignored; a quote joining several sentences is checked sentence by sentence). Edits made directly in the JSON would be lost if the script were run again.
