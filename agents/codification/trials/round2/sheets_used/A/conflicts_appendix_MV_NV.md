# Appendix: violations (MV, NV)

Read when you code an MV or NV entry.
Examples illustrate; the tests in `conflicts.md` §6 decide. Traces as in `conflicts.md`.

## MV: one kind per good harmed by an agent, in a way the work condemns [6 §3.1]

| Code | The good violated | Forms | Examples |
|---|---|---|---|
| MV-welfare | others' welfare, life, safety | greed at others' cost; cruelty; killing an obstacle; recklessness; neglect; leaving others to die | *Jurassic Park* (profit before safety); *28 Weeks Later* (Don leaves his wife) [6 §3.1] |
| MV-freedom | a person's or a group's freedom | coercion, confinement, control, forced treatment or sterilisation; choices barred by birth (genetic caste), shown as tyranny | *Dual* (the controlling mother); *GATTACA* (the in-valid barred from space) [6 §3.1] |
| MV-dignity | being someone, not something | using a being as a thing: harvesting, experimenting without consent, breeding to use, selling, disposing of | *Coma*; *The Island* (clones as spare parts) [6 §3.1] |
| MV-possession | what one made or keeps | theft of a formula or discovery; sabotage of a product | *Jurassic Park* (Nedry steals the embryos) [6 §3.1] |
| MV-belonging | what kin, a partner, a group or a maker owes; a bond the work honours, severed by anyone, whoever they are | betrayal, abandonment, disloyalty; the maker who abandons what it made; severing a bond the work honours | *Frankenstein* (Victor abandons the creature) [6 §3.1] |
| MV-integrity | a person's self-respect | making someone betray themselves (forcing an act against conscience, corrupting); one's own self-betrayal, shown as guilt | *Frankenstein* (Victor's guilt over William and Justine) [6 §3.1] |
| MV-security | protection, peace, safety | crime, terror, sabotage, mutiny or lawlessness the work condemns; a ban the work upholds, broken | rare; *Splice* (the human splice made against the employers' ban; also MV-received_order) [6 §3.1] |
| MV-received_order | what is not of human making | hubris, playing God, desecration of the body or the dead, defilement of kinds | *Deep Blue Sea*; *Flesh for Frankenstein* [6 §3.1] |
| MV-cleanliness | the flesh kept clean and out of sight | handling remains, opening bodies, wallowing in gore and filth, shown as a wrong in itself (not for what it serves) | none known yet [6 §3.1] |
| MV-knowledge | others' knowledge, or science's | lies, cover-ups, fraud, falsified results; suppressing research, persecuting the scientist, as the work presents it | *Warning Sign* (the cover-up); *Life in Bloom* (from the film's view) [6 §3.1] |
| MV-esteem | credit, standing, a fair share | stolen credit; discrimination denying standing; unearned privilege shown as injustice | *Junior*; *Life Story* (Franklin's data taken) [6 §3.1] |

## `vice` (closed list; `none` when no form fits) [6 §2.3] [6 §12]

| Good | Vices |
|---|---|
| welfare | `greed` · `cruelty` · `recklessness` · `neglect` |
| freedom | `tyranny` · `coercion` · `complicity` |
| dignity | `exploitation` · `objectification` · `cruelty` |
| possession | `theft` · `sabotage` |
| belonging | `betrayal` · `abandonment` |
| security | `lawlessness` · `sedition` · `terror` |
| received_order | `hubris` · `desecration` |
| knowledge | `lying` · `deceit` · `cover_up` · `fraud` · `obscurantism` |
| esteem | `plagiarism` · `stolen_credit` · `discrimination` · `humiliation` |
| integrity | `self_betrayal` · `hypocrisy` · `corruption` |
| cleanliness | `defilement` · `squalor` · `gore_display` |

Failing to rise against tyranny: `cowardice` or `complicity`, with `by_omission: yes`. [6 §2.1]

## Rules [6 §3.2] [6 §11] [6 §12]

- The violation needs no second bearer: the victim need not resist. [6 §11]
- `torn: yes` = the violator's hesitation is shown (temptation); the work still grants the vice
  nothing. [6 §12] [6 §1.3]
- `outcome` records what happens to the violation; the condemnation is not recorded again. [6 §12]
- NV: the good is usually welfare (body or mind), also belonging (a death that separates); never
  freedom (a disease takes what one can do, not what one may choose; a quarantine is done by
  someone: MT-D1). [6 §3.2]
- NV `source: unknown` when no agent is known; a threat someone made or released is never NV. [6 §12]
- Examples NV: *Lorenzo's Oil* (a hereditary disease fought by the parents); *Contagion*. [6 §3.2]

## Facts that show each [6 §12, "In the coding"]

| Entry | Look for |
|---|---|
| MV-welfare | `damage`, or help declined, with harm `intended` or `foreseen` |
| MV-dignity | `use`, `confine` or `damage` with consent not `agreed` |
| MV-freedom | `confine` with consent `overridden`; `rule` or `reject` `by_heredity` on jobs and rights |
| MV-knowledge | `conceal` with purpose not `protect` |
| MV-received_order | `defies` |
| MV-esteem | credit taken; context `access: unequal` |
| MV-belonging | `reject` within a relation |
| made threat | the `create`, `modify` or release by its makers, harm `foreseen` or by recklessness, and the threat's harm to its victims |
| NV | agents with agency `nonvolitional`, `instinctive` or `none` whose harm falls on the victims; the threat's `origin` (not a making or release); counter-acts (`care`, `prevent`, `confine`, `damage` of the threat) and their `success`; `practice_at_end`; fates |
