# Feedback, judgements-b02-adj

18 disagreements in five works; the portrayal never differed. None touched a carried value.

## Recurring disagreements, their cause, and a change that would prevent them

1. **Elements outside the minimum set, listed by one analyst only** (4: actions 5 and 7 of tt0684950;
   action 5 and TR of tt0113948). Cause: §6 "Also judged" admits any element the work "clearly
   endorses or condemns", with no test for "clearly". Change: say that a secondary act or figure is
   listed when a coded outcome or the resolution bears it out, and left out when the act is refused or
   never carried through; and say whether a helper group (a rearing tribe) is judged when its act is.

2. **Which entries a fate names** (3: EV in tt0684950, MQ in tt0112634, TE in tt0114658). Cause: §7
   asks for each entry that "bears on this ending" without saying when one does. I used: for a
   violator, every entry whose `outcome` the ending settles or leaves unpunished; for a victim or
   bearer, only entries whose wrong or question the ending act answers. Change: write that rule in §7.

3. **`minimum_set`** (3: GV and BF in tt0112634; action 5 in tt0113950). Two causes in §6:
   - The line on makers judged in place of a creature sits inside the "participant" bullet, and one
     analyst missed that it sets `minimum_set: yes` for a carried participant too. Change: give it its
     own bullet.
   - "Agent is a protagonist or antagonist" does not say whether an instigator counts (Farnsworth 2
     orders the tests). I read it as agents only. Change: say so.

4. **Direction of acts against or around a made being** (2: action 8 in tt0684950; action 11 in
   tt0112634). Cause: D5 and D6 both fit a hero fighting a made predator: "ends a threat that comes
   from its making" (-1) and "self-defence" (0). The nemesis works show the same border from the
   other side. Change: in D6, limit self-defence to opponents that are not products, or to fights
   in which the making plays no part.

5. **The change of a redeemed violator** (2: CO and HU in tt0114658). Cause: §8 asks for the value
   "after the turn" but does not say what to give a whole population with no act of its own, nor
   where to place a turn that no act codes. Change: a population with no coded act of repentance goes
   to `unmarked`; an uncoded turn goes after the last coded act the dossier tells before it, with
   `because_of: ["development"]`.

6. **Single cases.** `fate_just` of an instinctive creature (DN): §6 makes the creature `unmarked`,
   §7 is silent; I gave `unmarked`. `intervention_outcome` of tt0114658: §10 does not say whether the
   existence of made persons is itself a benefit; I counted only what the facts code as an outcome.
   Both deserve one line in the sheet.

## For the curator

- In tt0113950 the gene tests are `-1` by D4 (both analysts). Read as a practice of the cyborgs' own
  they would be `1`, and the count would then go against the portrayal.
- In tt0112634 the directions of actions 3, 5 and 8 lean on a purpose that only the Spanish source
  gives, and the enrichment doubts that source on the origin of the dinosaurs.

## Checks

Every file parses and every reference exists (`scratch/build.py`); `codify.py check` reports 0 files
with problems.

## Minutes per work

Not timed work by work. The clock read 19:58 after the first comparison and 19:59 (46 s) when the check
passed, so well under a minute per work after the reading.
