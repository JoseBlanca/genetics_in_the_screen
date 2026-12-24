# Feedback of fact coder facts-d06-c2

One work: tt0429422 *ReGenesis*, 29 units, 310 actions, 255 participants, 72 relations.
Validator: 0 errors, 3 warnings, kept on purpose:

- action 37 (twice): the outports' children are born with the inversion and are shown ill, so the
  `body: harm` is suffered and not only built in.
- action 139: the insulin-producing cells. The act is not genetic (trait `none`), so there is no
  trait to show as predicted.

Numbers below are the `order` of the actions.

## (a) Rules that were unclear

1. **Order in a series of many arcs.** The order runs on across units and also has to be story-world
   order. The arcs overlap in time and share people whose changes must follow the order, so I
   interleaved the units. The actions of one unit are therefore not consecutive. The sheet could say
   which is wanted.
2. **A vision or a glimpse of the future.** 4.13 shows an inquiry about the pandemics, presented as a
   glimpse of the future, perhaps the experience of an injured man. No rule says whether this is part
   of the story. Coded as events (303 to 310).
3. **A claim that the story neither confirms nor refutes.** Walsh says that he is cloning Christ (1.3).
   A `reveal` seems to need something true and a `conceal` a proven lie. Coded `reveal` (49, 55).
4. **Accidental release by somebody who acts on purpose.** Rafause's mosquitoes escape (1.10, action 24)
   and ValTest ships live virus by mistake (4.13, action 303). The agency of the work done is
   intentional and that of the release is not. I kept `intentional` with success `not_applicable`.
5. **Ordinary biology with cells.** Where stem cells are turned into tissue or put into another person
   with no gene altered, is it genetic? Not genetic for Jill's insulin cells (2.4, action 139);
   `biologic` for Bob's stem cells in monkeys, Nina and the leaders (4.8 to 4.12), because they carry
   the altered trait.
6. **Waking a dormant virus of the genome.** The Manfords' chemical (2.13, action 172) could be `free`,
   `modify` or `damage`.
7. **A mutation with an environmental cause.** The tellurium of the cable mutates a soil bacterium
   (1.8, action 82): agent `none` and origin `natural`, although the metal is man-made.
8. **Gene therapy.** One act is both an experiment on a person and a change of their genes. I coded
   `use` and `modify` for the leukemia trial (18, 19) and for Owen (219, 220), but only `modify` for
   Bob's eye (245), where it is a treatment.
9. **A death that is not stated.** Popov takes poison (1.13, "not stated in words"), Danny Dexter is
   called dead only in a coma vision (1.12) and Caroline Morrison's death is only implied. Coded as
   deaths (122, 110, 188), with doubts.

## (b) Values that the lists lacked

- `genetic_status`: **chimera** (3.2, Julie Henshaw: two fertilised eggs fused).
- `social_axis`: **sexual_orientation** (2.9, the "gay gene").
- `kind`: **prion** (1.5), neither a microbe nor a mere thing.
- A mark for actions **foretold**, seen only in a vision or a glimpse of the future (4.13).

All four are in `proposals`.

## (c) Where the sheet did not decide, most important first

1. The future of 4.13 as part of the story: it decides the ends of Bob, Nina and Riddlemeyer, and the
   end of the clone's arc.
2. Bob, Roth and the clone against the target of actions per season: 38 actions kept.
3. Who is behind the magnetobacterium and the smallpox. Season 3 and season 4 give different accounts:
   Riddlemeyer names a secret American programme for the smallpox, Bob later names Roth. I followed the
   last account given within each arc.
4. Consent of Bob to the taking of his stem cells (252): David speaks of a kidnapping, Bob and Roth of
   his own wish. Coded `agreed`.
5. Nina after she receives Bob's cells (254): `use` only, or also altered.
6. The retrovirus woken in the clone's germ line (304): a new `disease_variant` on a `cloned` origin,
   or a change of origin to `altered`.
7. Charringa and the planted evidence (148): David accuses him, nobody admits it.
8. Context for a whole series: `regime` clandestine and `access` imposed describe the main arcs, not
   the ordinary trials and tests met on the way.

## (d) Units too thin to code

- **Bob's dog**: a search for one gene that fails and a goodbye; 3 actions, and the dog's end is not
  told. Coded, but it carries little.
- **Ep 3.10 "Unbearable"**: 5 actions, coded, but the plot rests on one source and has no dialogue.
- **Cloned Christ**: 6 actions; the cloning itself is never shown.

No unit was left uncoded.

## (e) Minutes

About 17 minutes by the clock for the one work (13:56 to 14:13).

## Procedure

- The working script `scratch/acts1.py` was edited once with plain `python3` instead of `uv run`. It
  touched only that helper file.
- The central conflicts were written before the coding and have not been changed.
