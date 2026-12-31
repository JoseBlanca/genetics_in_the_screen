# Feedback, facts-b08-c1

## (a) Rules that were unclear
- **Using an inherited gift** (tt0138089, "she creates a sphere that protects the alien ship"): is an act that uses the power a gene gives `by_heredity: yes` ("the agent's own heredity")? I coded `yes`, technique `none`. If this is not meant, every power used by a mutant should be `no`.
- **An unproven origin** (tt0244684, "The film leaves the theory unproven"): the sheet gives `contested` for `origin` and for agents, but does not say whether the alleged making is then coded as actions. I coded them, with the virus's origin `contested`.
- **"Plans never carried out" against an act under way** (tt0636177, "plans to breed her with a genetically altered ape-man"; tt0224772, "Their primary objective is to expose the plot and destroy the supply"): captive already held, battle already joined. I coded both acts, `stopped` and `not_stated`.
- **Trait worsened by an inherited variant** (tt0779668, "now he's dumb as a chimp"): §5.7 puts the onset on the `transmit`, but the validator warns about `harm` on a product. I left `harm`: the two warnings are deliberate.
- **`expression` of a `transmit` by unknowing parents** (tt0138089, tt0779668): §5.5 asks what the agent predicted, and a nonvolitional agent predicts nothing. I coded whether the trait shows as the story's characters say it will.
- **`reveal` or `argue` for a disputed fact** (tt0244684, the forum talk): I used `reveal`, `failed`.
- **Teaching a being to use its gift** (tt0138089): `raise` was the closest act.

## (b) Values needed and not in the lists
- `relation`: a blood relative other than parent or sibling (tt0779668). Proposed `genetic_relative_of`.
- `relation`: allies (tt0224772, Chang and Hawkins). `partner_of` used, with a doubt.
- `act`: selling or auctioning a genetic product (tt0224772). Proposed `trade`; `use` coded.
- `claim`: an idea about whether something was made or natural (tt0244684). Proposed `made_origin`.
- `social_axis`: sexuality (tt0244684). Proposed `sexuality`; `none` coded.

## (c) Where the sheet did not decide, ranked
1. tt0244684, actions 1-3: the alleged making, testing and spread of HIV coded as done, though the theory stays unproven.
2. tt0636177, action 12: the end of the workshop rests on one unlabelled line ("Now, no one can ever do this again.").
3. tt0636177, action 7: `use` stopped, or `confine` alone.
4. tt0779668, the idea tested: `borne_out` `yes` (heredity still decides, through the Y chromosome) or `mixed` (the claim about all Simpsons is refuted).
5. tt0224772, action 2: the auction as a genetic `use` with `biologic`, and Dr. Fong as an agent beside the unnamed marketer.
6. tt0636177: the ape-men's attack is merged into the discovery it leads to, not coded as a `damage`; no injury is stated. A second coder may well code it.
7. tt0138089, action 11: Lisa's rescue is inferred from the ending; no sentence states it.

## (d) Units too thin to code
None: no work was in units. tt0224772 is `coding_basis: thin` (no resolution in any source).

## (e) Minutes per work
From the clock, rounded: reading the dossier, coding and validating.

| Work | Minutes |
|---|---|
| tt0138089 | 4 (includes a failed attempt to generate the file with `jq`, which was not permitted) |
| tt0779668 | 1 |
| tt0224772 | 1 |
| tt0244684 | 1 |
| tt0636177 | 1 |

## Procedure
- For each work the file with only the header and `central_conflict` was written first, and the sentence was not changed afterwards.
- `scratch/` holds unused helper files (`defs.jq`, `tt0138089.jq`, `gen.sh`) from that attempt. The final files were written by hand.
