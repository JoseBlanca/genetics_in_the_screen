# Feedback, facts-b14-c1

## (a) Rules that were unclear
- **tt15137876**, "even tries explosives on them, which they survive": §5.2 makes driving off pests an act of `nature_practice`, while §2.1 leaves out acts whose applied knowledge cannot be named. Coded as pest control, with a doubt.
- **tt15423134**, the cull: `consent` is asked of an animal's owner in `veterinary` and is `not_applicable` for an animal in `nature_practice`; the sheet does not say which wins when one act has both fields.
- **tt15423134**, `access` for `nature_practice`: "done to people who cannot refuse it" does not say whether owners forced to let their animals be killed count.
- **tt15702184**, Nikko wound up: is a trading company whose people also tend the crop "an institution of a field" (A7)?
- **tt1623013**, "Dunbarton plans to dredge the marsh": plans never carried out are not coded, yet the plan is what the `halt` stops, so the threat shows only through the rezoning.
- **tt15702184**, the Expo presentation: the validator asks for a `practice_kind` on a `reveal` of `nature_practice`; the sheet does not say so outright.
- **tt15909030**, Rebecca: the settled field is `psychiatric`, while the dossier and the enrichment say the profession is not stated.

## (b) Values needed that the lists did not have
- `practice_kind`: protecting herds from a disease (tt15423134); `farming_forestry` was used.
- `act`: inventing a device (the neuro inhibitor, tt15909030); it was merged into its uses.
- `act`: giving an award (the gold medal, tt15702184); `rule` was used.

No `proposals` entry was written for these; each work's `doubts` or this list records them.

## (c) Where the sheet did not decide, ranked
1. tt15909030: whether the attack Aiden enters is the same as the one that cut contact, and whether the travellers die or escape ("were remade" at the moment of death).
2. tt15423134: whether Jeff is an agent of the cull; it is only implied.
3. tt15909030: how to code the invention of a device.
4. tt15137876: whether the explosives against the ducks are `nature_practice`.
5. tt15702184: the field of the company's end, and its place in the order.
6. tt1623013: who hands over the report (coded as Roxy).

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
The five works were read, drafted and validated together, so there is no measured time for each. All five took about 8 minutes between the first and the last clock reading, 02:11 to 02:19, or about 1.6 minutes per work on average. The initial reading of the sheets came before the first clock reading.

## Procedure
- All five dossiers were read before the first `central_conflict` was written, not one work at a time. The five sentences were written before any coding and have not changed.
- The files are assembled by `scratch/assemble.py` from the drafts in `scratch/`. `scratch/assemble.jq` and `scratch/assemble.sh` were never used: the shell refused them.
