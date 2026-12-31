# Feedback, facts-b12-c1

## (a) Rules that were unclear

- **Changed timelines** (G6, S2, `backstory`). *X-Men: Days of Future Past*: "The Sentinel program is
  decommissioned, altering the timeline"; *Gintama*: "travels back to the war and ... defeats the Enmi
  before the curse starts". The sheet does not say whether `order` follows the date or the chain of
  causes, nor which `story_end` counts for someone who dies in one timeline and lives in the other
  (Trask). I followed the causes and coded the ending that stands.
- **One person at two times** (S6). *Gintama*: the present Gintoki kills the future Gintoki. I coded two
  participants, linked by `shares_genome_with`.
- **A pathogen that seems to act with aims** (§5.3). *Gintama*: the virus "analyze[d] the human genetic
  gene" and "create[d]" another. Coded `nonvolitional`, though the text gives it a goal.
- **`expression` in a nonvolitional `transmit` or `create`** (§5.5). It asks what the agent predicted,
  and the agent predicts nothing. *Anselmi*: "uncontrollable changes in his body".
- **Accidental infection** (§5.2). *Bones*: "Arastoo accidentally comes into contact with the remains".
  The rule wants the outcome on an intentional act, but the dossier names none.
- **`technique` and `trait` of a `use` done by status** (§5.4). *Cloud Atlas*: clones kept as servers. I
  used `none` and `whole_genome`.

## (b) Values missing from the lists

- A relation for the same person at another time (*Gintama*); `shares_genome_with` is only the closest.
- An act for threatening to tell (*Anselmi*, Eeva to the vicar): coded as a `reveal`, `stopped`.
- An act for sending someone on a mission (*X-Men*, Logan sent to 1973): coded as `care` of the mutants.

Each has a `proposals` entry in its work's file.

## (c) Where the sheet did not decide, ranked

1. Order, backstory and endings with two timelines (*X-Men*, *Gintama*).
2. Who transmits a trait when the dossier only infers the source (*Anselmi*, the vicar).
3. Whether a serum that "affects my DNA" is a `modify` or a drug (*X-Men*, Xavier).
4. `regime` and `access` for a made pathogen that is no intervention on offer (*Gintama*: `imposed`;
   *Bones*: `not_applicable`).
5. Whether guilt known only from an investigator's accusation is a fact (*Bones*, Thorne).
6. How much of a six-story film is on the thread (*Cloud Atlas*, the 1849 story).

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

Approximate, from the clock times of the validator runs.

| Work | Minutes |
|---|---|
| Cloud Atlas | 1.5 |
| Gintama | 1 |
| Bones | 1.5 |
| X-Men: Days of Future Past | 2 |
| Anselmi | 2 |
