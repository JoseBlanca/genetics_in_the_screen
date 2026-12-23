# Feedback, facts-b11-c1

## (a) Rules that were unclear

- **A test whose telling is not described** (§5.2 "a test and its telling"; tt1263287). "Genetic testing revealed they all carry the CDH1 gene": the siblings know the result, but no file describes who told them. I coded the `discover` only.
- **Accidental exposure to a substance** (§5.3; tt1543920). "Hun ... is accidentally exposed to it and turns into a mutant turtle". The sheet names the pathogen as the agent of a contagion, and says nothing of a mutagen, which is a thing. I wrote agent `not_stated`, agency `nonvolitional`.
- **An order given whose execution is not shown** (§5.2 "plans never carried out"; tt1883002). "Sophia orders her people around the world to begin", and the order to end Leila's life. I coded both as `unresolved`.
- **The next episode's dossier** (§2, "serial part"; tt1883002). The sheet allows reading it for the resolution, but the prompt lists the files that may be read and this one was not there. I did not look for it.
- **Technique of a `conceal`** (§5.4; tt1471520). Hiding that extra clones were made: `none`, or the technique of what is hidden?
- **`expression` of a `transmit`** (§5.5; tt1263287, tt1376282). The parent designs and predicts nothing. I used `partly` where the disease showed in one of three children, and `not_stated` where the story does not decide whether the gene acted.

## (b) Values needed and not in the lists

- `motive`: `hatred` (tt1543920, the plan to wipe out all Turtles; proposed).
- `technique`: `passage`, a microbe grown in a living host so that it changes as wanted (tt1883002; proposed). I used `mutagenesis`.
- No act fits a guilty plea (tt1376282; coded `confine` by the boy of himself) or paying a settlement (tt1471520; coded as an outcome of the `reveal`).

## (c) Where the sheet did not decide, by importance

1. tt1376282, action 12: Jono pleads guilty because he believes he was born evil. It ends his story, and no act names it.
2. tt1376282, action 2: whether the killing is `by_heredity` and its agency `contested`, when the claim that the gene caused it is what the trial leaves open.
3. tt1883002, action 9: a release ordered but not shown, `free` unresolved or not coded; with it, `thin` or `complete` for a serial's penultimate episode.
4. tt1471520, action 5: whether a customer's complaint that a clone does not behave like the original voices the idea that DNA decides.
5. tt1263287, actions 7 and 9: preventive surgery because of a gene, coded `care`, technique `none`, `by_heredity: yes`; and whether the lost stomach is a `body` harm.
6. tt1543920, action 6: capture, DNA scan and attempted killing kept as one `discover`.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

By the clock, from reading to a clean validation. The validation of works 1 and 2 was finished during the next work.

| Work | Minutes |
|---|---|
| tt1263287 | 1.5 |
| tt1376282 | 1 |
| tt1471520 | 1 |
| tt1543920 | 1 |
| tt1883002 | 1 |

The validator reports no errors. Its one warning (tt1263287, action 1) is left as it is: Tricia's cancer is shown as a harm she suffers. A script (`scratch/check_quotes.py`) found every quote in the dossier or the enrichment file.
