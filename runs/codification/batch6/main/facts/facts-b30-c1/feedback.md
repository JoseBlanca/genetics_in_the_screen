# Feedback, facts-b30-c1

## (a) Rules that were unclear

- **A drug that alters genes** (tt8489330; "Anthem is a drug that alters the user's genetics", ep. 2). §5.4 says a drug is not genetic, but "changing or repairing genes" makes an agent genetic. I coded its effect as `modify` and gave its making no `create`, since a drug is not a being or a biological agent.
- **A guardian who refuses a research use** ("The parents refused to let him be a test subject", ep. 12). The declined-act rule makes the parents agents of a stopped `use` on their own child, which reads oddly; and the consent key has only a guardian who agreed (`proxy`), was misled, or did not exist.
- **An inborn property not said to be inherited** (Kirill's antibody, ep. 12). The sheet does not say whether `by_heredity` and `genetic_status` apply when the story gives someone a special body from birth but does not tie it to genes.
- **A drug offered as medicine and refused** (Jeffrey, ep. 10): `care` declined, by analogy with a gene therapy refused, though the same drug given to others is `use` plus `modify`.
- **`stance` on a `reveal` about knowledge**: the format lists it as a default, but the validator asks for it to be written.

## (b) Values missing from the lists

- `consent`: a guardian who refused.
- `technique`: a drug or serum that changes genes (`mutagenesis` used).

No `proposals` entry was made; the closest values were used and the choices are in `doubts`.

## (c) Where the sheet did not decide, ranked

1. Whether what is done to Kirill for his antibody is `by_heredity` (actions 4, 17, 20): this decides whether those actions count as genetic.
2. The technique of Anthem: `mutagenesis`, `engineering` or `biologic` (actions 2, 3, 7, 10, 11, 23).
3. The end of Cooper: arrest (`loss`) or death at Zabel's hands. The dialogue does not state the death; one review suggests it.
4. Who killed the Esperanza members (action 16): Cooper is inferred from the power struggle.
5. Popp's motive: blackmail or belief in the science (actions 10, 11).

## (d) Units too thin to code

None: the work is one storyline.

## (e) Minutes per work

- tt8489330: about 5 minutes.
