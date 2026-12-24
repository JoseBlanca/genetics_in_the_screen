# Feedback, facts-d04-c2

One work: tt22084616, *Spider-Man: Brand New Day*. "enr." is the enrichment file.

## (a) Rules that were unclear

- **Gene silencing with a removable device** (§5.1 A2/A3, §5.4). The inhibitor "employs siRNA to
  suppress" powers; Peter calls it "gene silencing", MJ "like altering your DNA" (enr.). The key asks
  whether the genome changes; the sheet does not say whether silencing expression counts. I coded
  `care` (on Peter and Banner) and `damage` (on Jean), technique `biologic`, so one device gets two acts.
- **Powers with no stated genetic origin** (§4.1, §5.4). Wikipedia calls Jean a "young mutant"; the
  dialogue never says "mutant" or "gene" of her (enr., corrections). The sheet names the X-Men under
  `new_mutation`, but not what to do when only a secondary source gives the label.
- **A change that comes back or grows later** (S4, §5.1). "emotional trauma accelerated mutations in
  his arachnid DNA": a new `modify`, or an outcome of the bite? I coded a new `modify` with agent `none`.
- **`hybrid` and `kind`** for a person with foreign DNA who lives as a human ("Exogenous DNA.
  Arachnid."; "half-human, half-spider").
- **Taking off one's own inhibitor**: coded `halt` (a project renounced); A7 does not mention
  treatments given up.

## (b) Values missing

- `technique`: a natural transfer of foreign DNA (the spider bite); proposed as `natural_transfer`.
  `mutagenesis` covers only the radiation.

## (c) Where the sheet did not decide, ranked

1. Whether the Grey sisters' powers are genetic: the experiments on them (actions 4 and 20) are
   genetic only through this.
2. The act for the inhibitor: `care`/`damage` or `modify` (actions 3, 11, 13, 15, 16).
3. Whether the end of the DODC's experiments is a `halt`. No source says the programme or machine is
   ended, so I coded the experiment `stopped` and the investigation as a `rule`.
4. How far the thread reaches into the action plot. Left out: Jean's possession of MJ, Castle's shot,
   Peter's shielding of Jean, her keeping him alive, and the DODC scan of his DNA (genetic, but its
   scene is not described).
5. Sara's death: an outcome of the experiments, or a separate killing.

## (d) Units too thin to code

None: a film, not in units.

## (e) Minutes

- tt22084616: about 4, from the start of reading to the last validation.
