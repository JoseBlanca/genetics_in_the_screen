# Feedback, facts-b13-c1

## (a) Rules that were unclear

- **tt2903538, S1.** A biography of a geneticist where the drama is the family's, not the genetics'. The quarrel ("he did not want her in the lab and that she has spoiled everything") and the daughter's reconciliation ("helps her resolve the confusion") pass only by S1 (d). The sheet does not say whether research on heredity makes the researcher's family story part of the thread.
- **tt2903538, §5.4 technique of a `reveal`.** Teaching a fact of genetics, or telling that something was made, has no technique of its own. I used `none` in the four works that have one ("Both teach Betsey about the science").
- **tt3174338 and tt3421246, §5.2 made germ and its cure.** An antivirus "made from his blood" is ordinary medicine by the 2026-12-22 rule, though §5.4 also says that antibodies make an unclear remedy biological. I followed the 2026-12-22 rule.
- **tt3421246, `use` with a change of the germ.** The villain breeds the virus in a pregnant woman until it has "finished evolving". The two-action rule speaks of experiments that change the subjects' genes; here the germ changes, not the host. I coded a `use` of the host and a `modify` of the virus.
- **tt2975590, consent of a corpse.** Zod's body is a `source`. The consent key asks whether the patient could decide "in the story"; I read a dead man as unable (`no_one`).
- **tt2975590, a machine as agent.** The ship's voice tests a sample, warns and obeys. Nothing says when a machine deliberates; I used `intentional`.

## (b) Values needed and not in the lists

- **technique:** experimental crosses and linkage mapping (tt2903538, "calculating crossing-over frequencies"). Coded `inference`.
- **claim:** an idea about science in general, not heredity (tt3421246, "the same wisdom almost destroyed us"). Coded `natural_order`.
- **claim:** a champion's quality that is both talent and temperament (tt3462880, "this girl's heart"). Coded `mind`.

None was entered in `proposals`: the closest value was usable each time, and each is a doubt in its file.

## (c) Most important places where the sheet did not decide, ranked

1. How far the family drama of a real geneticist is on the thread (tt2903538).
2. A made creature that grows stronger under attack: an outcome or a `modify` (tt2975590, "adapting to every attack").
3. A germ said to be released in one line and stopped in the rest of the story (tt3421246): coded `free`, `stopped`.
4. Halt when a company is "taken down" and the end of its genetic project is only implied (tt3462880: coded), against a general's arrest with nothing said of the project (tt3174338: not coded).
5. Agents of unlabelled lines: a named speaker when the source says "apparently", else `not_stated` (tt2903538, tt3174338) or the group.

## (d) Units too thin to code

None: no work was coded in units. tt2903538 is the thinnest: its plot is known in outline, and the order of its laboratory scenes is not stated.

## (e) Minutes per work

From the clock between validator runs (the second and third works were validated together, so their split is approximate):

| Work | Minutes | Actions |
|---|---|---|
| tt2903538 | 1.5 | 10 |
| tt3174338 | about 1 | 17 |
| tt3421246 | about 1 | 16 |
| tt2975590 | 0.8 | 9 |
| tt3462880 | 0.8 | 10 |
