# Feedback, facts-b05-c1

## (a) Rules that were unclear

- **An agent that transforms its host but is not a germ** (§5.4 "biological agent or drug", A2). *Primal Rage*: "The
  monkey had an abnormal reaction to synthetic protein that I'm developing", after which "an infection passes by
  bite". No germ is said to be made, so I wrote no `create`, but the infection needs a participant and an origin
  (`engineered`). *Curse II*: a venom whose "foreign DNA" replicates in the host. I used `contagion` in both.
- **`expression` of a `modify` with no intentional agent** (§5.5). The rule speaks of what the agent designed or
  predicted, yet the *Bad Seed* example gives `as_predicted` to a nonvolitional `transmit`. I wrote `not_applicable`
  for bites (*Primal Rage*, *Curse II*) and `as_predicted` for the inherited madness (*Dogra Magra*).
- **Events told only by unreliable narrators** (G4). *Dogra Magra*: "the film blurs dream, memory and delusion without
  settling the truth". I coded the accounts as told, with `borne_out: open` and doubts. The sheet says how to mark a
  contested agency, not a contested event.
- **Stealing genetic material for a making** (S4 against the `use` of DNA in §5.4). *Superman IV*: "Lex Luthor steals a
  strand of Superman's hair and uses it to create...". Merged into the `create`, with Superman as `source`.
- **Bomb tests and `regime`** (§7). *Curse II*: people caused the mutation, but nobody intervened in genetics. I chose
  `natural_only`.
- **`thin`** (§8): "no resolution stated" or "fewer than 3 actions". *Primal Rage* has 18 actions and no stated ending.

## (b) Values needed and not in the lists

- `relation`: remote descent. *Dogra Magra*: "The Kure family are direct descendants of Wu Ching-hsiu". Coded as
  `genetic_parent_of`; proposal `genetic_ancestor_of`.
- `relation`: other kin. Lenny is Lex's nephew (*Superman IV*) and Moyoko is Ichiro's cousin (*Dogra Magra*). Left out;
  no proposal made, since neither tie is at issue.

## (c) Where the sheet did not decide, most important first

1. *Primal Rage*: whether the rage is genetic at all (`modify`) or an ordinary infection (`damage`), and so whether the
   work is coded in full or as `minor`.
2. *Dogra Magra*: whether to code the murders and the experiments that the film never confirms.
3. *Superman IV*: whether Nuclear Man is a `clone` or an engineered being made from Superman's cells.
4. *Curse II*: who causes the snakes' mutation (the bomb tests, or no agent), and who kills Clark.
5. *Two Many Georges*: the copy's end, `loss` or `death` (he says he will dissolve, but it is not shown).

## (d) Units too thin to code

None: no work in this batch is coded in units.

## (e) Minutes per work

Approximate, from file times; reading and coding overlapped between works. The whole batch took about 6 minutes from
the first dossier to the last validation.

| Work | Minutes | Actions |
|---|---|---|
| tt0094074 Superman IV | 2 | 12 |
| tt1287178 Two Many Georges | 1 | 11 |
| tt0102709 Primal Rage | 1 | 18 |
| tt0223154 Dogra Magra | 1 | 13 |
| tt0094929 Curse II | 1 | 9 |

## Notes

- *Primal Rage* is over the target of 15 actions: four are the spread of the infection to new patients (S4, S5).
- The files are built by `scratch/w1.py` to `w5.py` with `scratch/fb.py`, which also checks that every quote is in the
  work's dossier or enrichment file. All of them are.
