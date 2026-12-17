# Feedback: fact-p2-b23-c1

Work: tt6045840 *Black Lightning*. I coded it in 6 units, the enrichment's arcs: Pod children, Convict metas, Inheritance, Occupation, Harvesting and Rebuilt Jennifer. It has 88 actions.

## (a) Rules that were unclear

1. **Is a "vaccine" or a drug that forms the meta-gene a genetic act, and which technique does it take?** Sheet §5.4 lists "a vaccine" as a biological agent, but it puts "a drug... chemical" outside genetics. In the dossier Proctor calls the agent "a chemical", Gambi and Lynn call it "a vaccine", and in S3E5 it is the "metagenic vaccine in Green Light". The series then says the meta-gene was "formed artificially from Green Light" (S2E2). I coded it as `modify` with `biologic`. A coder who reads "chemical" would code `mutagenesis` or make the act non-genetic.
2. **Variant origin when the gene is inherited but the powers are induced.** The S3E14 passage reads: "Their experiments activated his dormant meta gene". Jefferson took the vaccine ("we did know he didn't inherit them"), but the family is stable "because you're related to the original meta". `variant_origin` takes one value and has no `contested`.
3. **Is a "stabilization cure" `care` or `modify`?** Lynn: "this occupation won't end until I stabilize the meta-gene itself" (S3E5). The A2 test ("an existing genome changes?") does not settle whether stabilising a gene changes the genome.
4. **`create` when a copy is made by a machine and also taken by an entity.** The S4E5 passage reads: "once the energy is fully rendered and all of the DNA sequencings has been decoded"; the S4E13 dossier reads: "stole Jennifer's DNA to make itself a physical body". It is not clear whether the agent is the maker (Gambi), the taker (the entity), or `contested`. "Several only when they act together" does not cover two agents who act unknowingly in one making.
5. **Foresight when the agents of one act foresee differently.** S2E5: Jace knew half the children would die, but Lynn, whom she had deceived, did not. Foresight is set per outcome, not per agent.
6. **Halt of a project that was never begun.** S4E9: Lynn renounces "fixing" her family after a dream. I coded `halt` of the practice "suppressing the meta-gene", but the sheet does not say what the patient of a halt is when no samples or records exist.

## (b) Values I needed that the lists did not have

- `relation`: **`genetic_relative_of`** (great-uncle, cousin). Gravedigger is Jefferson's great-uncle, and that kinship explains the family's stable powers. I coded the closest value, `genetic_source_of`, and wrote a proposal.
- `variant_origin`: **`inherited_and_induced`**, or `contested`. It applies to Gravedigger, Jefferson and Brandon (see a2).
- `kind`: **`energy_being`** for the ionosphere entity. I coded `contested` with `supernatural` and `human` as candidates.

## (c) Where the sheet did not decide, ranked

1. **Unit segmentation of a 58-episode series with overlapping arcs.** The enrichment's arcs overlap: the convict-metas arc sits inside the pod arc, and S3E8 and S3E13–S3E16 belong to both the inheritance and the occupation arcs. I assigned each action to the arc whose question it serves, so the units are my judgement.
2. **S8 targets in long serial arcs.** Four of the six units are above 15 actions (Occupation 25, Pod children 20, Inheritance 16), because each test and its telling counts as two actions and each arc covers a full season.
3. **The thread boundary for acts against people suspected of a genetic status.** Tavon was detained as a meta although his test was negative, then killed by Painkiller while crossing back. I kept his death under S1(d) and recorded a doubt.
4. **Covert manipulation of a scientist.** Odell secretly conditions Lynn into Green Light addiction while she self-tests a Green Light extract. The sheet does not decide whether her consent is `agreed` or `deceived`.
5. **Regime in a world that changes from secret experiments to open, imposed testing** (season 1 versus season 3). I coded one value, `clandestine`.

## (d) Units too thin to code

None. The enrichment lists the episodes where genetics is only the setting (S1E1–S1E4, S2E7–S2E9, S4E3, S4E7, and S3E2, S3E6, S3E7, S3E10). I gave them no actions except where an arc's act happens in them; for example, Blair's stabilisation deaths (S3E10–S3E11) are action 52.

## (e) Minutes per work

- tt6045840 *Black Lightning*: about 15 minutes by the system clock (08:28 to 08:43), for reading 49 episode dossiers and coding 88 actions.
