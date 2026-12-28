# Feedback, conflicts-b13-c2

## (a) The sheet

- **K3a, §3 MT-A1, §7 `mode` (tt4171032).** The sheet lets the order speak through a catastrophe (`implicit`). Here it speaks through copies that fade and losses cloning does not prevent, which is less than a catastrophe. I read K3a as covering it. It would help to say whether a wish shown to be vain is enough for MT-A1.
- **K3a against NV (tt4171032).** When mortality is held by an MT-A1, the sheet does not say whether one particular death that is grieved in its own scenes can also be an NV. I coded both, the NV as secondary.
- **AC-G2 `borne_out` (tt4171032).** The clone's claim to be Emily is contested by nobody, which §0 takes at face value, but the story shows memory and feeling lost. I chose `open`.
- **§3 AC-G1 (tt4171032).** "The work asks whether the being is a person": unclear whether a contrast staged without words (exhibited, then mourned) counts as asking.
- **§5 MT-A1, pole 2 (tt4881806).** `belonging` is not among the goods listed for what the making serves, though cloning a lost child serves exactly that. I used `belonging`.
- **§5 MT-A1 (tt4881806).** Malcolm argues against the making, while his opponents defend the lives of what was made, not the making. I kept one MT-A1 with the made beings' welfare on pole 2.
- **§2 M7 (tt4881806).** Freeing animals at people's risk fits both a circle (B1, humans and others) and a count (B3). I chose B3 as a foreseen evil.
- **§3 "named, shown violator" (tt4913936).** The oppressor is a whole population. I accepted it because its laws act on the heroes in scenes.
- **§4 vices (tt4981404).** `security` has no listed vice for sabotage; it is listed only under `possession`. I used `terror`.
- **Format, NV.** There is no field for the good harmed, though §5 speaks of one. I put it in the `conflict` label.

## (b) The fact coding

- **tt4881806:** no act for Wheatley tranquilising Owen and abandoning Owen, Claire and Franklin, nor for Zia taken hostage. The first is cited with a dossier quote in an MV-welfare whose `acts` holds only the shot at Blue; the second is only in the doubts.
- **tt4881806:** Owen's argument against opening the last door exists only as evidence of action 24, so his pole in MT-B3 has a bearer and no act.
- **tt4881806:** the eruption and the gas leak are not coded; both are only context for MT-A1 and MT-B3.
- **tt4511566:** no act for the order that no bitten person board, for putting the scientists ahead of the Vice President, or for the SEAL who stays behind. No entry was opened on them.
- **tt4171032:** Emily's advice to the child to live well is not an act; it is only in the doubts, as support for the answer.

## (c) Minutes per work

The works were read and coded together, not timed one by one. The clock showed 01:39:53 just after the sheet was read and 01:41:47 when the check passed: about 2 minutes for all five, an average of under half a minute each. tt4881806 took the largest share.

## Check

`codify.py check` reported 0 files with problems. The scratch script `scratch/build.py` also checks that every id, order and relation exists and that each act on a pole has a bearer of that pole as agent.
