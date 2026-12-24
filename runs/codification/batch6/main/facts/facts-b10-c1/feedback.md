# Feedback, facts-b10-c1

## (a) Rules that were unclear

- **Experiment or production (§5.2, use + modify), *Far Cry*.** "Krieger has been known to perform genetic experiments on humans", but he also delivers commissioned soldiers. I coded the pair `use` + `modify` for the group and a single `modify` for Max. The sheet does not say whether the pair applies to each subject.
- **Infection by bite, *Zombie Strippers*.** "The star dancer, Kat, is attacked by Byrdflough". The agent of a contagion is the pathogen (§5.3), so the biter disappears from the action. The sheet does not say whether the attack is also a `damage` by the zombie.
- **Chosen infection, *Zombie Strippers*.** "Other strippers, facing competition, choose to become zombies". I made the dancers the agents and the virus the technique (`contagion`); §5.3 could be read as always giving the virus.
- **One body, two wills (S6), *Dr. Jekyll and Mr. Hyde*.** I coded two participants. The sheet does not say so, nor whether the act that brings out the second is `modify` or `create`.
- **A vaccine whose research goes "down to the gene level", *20th Century Boys 3*.** §5.4 makes a cure genetic when "its genes" are discussed. Here the genes are the virus's, not the vaccine's. I coded Kiriko's new vaccine as genetic and her first one as ordinary medicine.
- **An enzyme in the food that "jump-starts evolution", *Pandorum*.** The effect appears only in descendants. I coded `modify` on the passengers and `transmit` from the woken ones to the mutants.
- **`expression` on a `modify` or `transmit` by a non-volitional agent.** The key speaks of what the agent designed or predicted. I used what the maker had designed.

## (b) Values needed and not listed

- `relation`: a link between two wills in one body (Jekyll and Hyde). Proposed: `other_self_of`.
- `claim`: nothing fits Friend's "Mankind overpopulated" speech, which uses descent from one woman without saying that heredity decides anything; coded `group`.

## (c) Where the sheet did not decide, ranked

1. *Dr. Jekyll and Mr. Hyde*: Jekyll and Hyde as one participant or two, and so the act of the serum. Most of the file depends on it.
2. *Zombie Strippers*: who released the virus. Wikipedia names the Bush administration and the dialogue points to the doctor. I followed the enrichment and kept the administration as beneficiary only.
3. *Pandorum*: how to split the enzyme, the waking and the descent into actions, and which passengers become `altered`.
4. *Far Cry*: Krieger's end. One source leaves him stranded, another reads it as his death; coded as death.
5. *20th Century Boys 3*: whether the new vaccine is genetic, and whether Kanna's "devil's child" is a `lineage`.
6. *Zombie Strippers* and *Pandorum*: whether zombies and mutants act as `intentional` or `instinctive`.

## (d) Units too thin to code

None: the five works are films.

## (e) Minutes per work

Clock time, reading the dossier included. The sheet and the format were read before the first work. Works were partly overlapped (the next dossier was opened in the same step that built the previous file), so the split is approximate; the start and end times are from the clock.

| Work | Minutes |
|---|---|
| tt0400426 Far Cry | about 1.5 |
| tt0960890 Zombie Strippers | about 1 |
| tt1159984 Dr. Jekyll and Mr. Hyde | about 1 |
| tt1181919 20th Century Boys 3 | about 1 |
| tt1188729 Pandorum | about 1 |

## Procedure

- The `central_conflict` of each work was written to its file before that work was coded, and not changed.
- The files are built by the scripts in `scratch/`; `scratch/quotes.py` checks that each quoted passage appears in the dossier or the enrichment.
