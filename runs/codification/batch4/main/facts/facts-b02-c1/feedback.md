# Feedback, facts-b02-c1

## (a) Rules that were unclear

- **§5.4, technique of a `reveal` or `conceal` of a genetic fact.** Nothing says whether it is `none` or `not_stated`. I used `none` (genetic, but telling has no genetic method): *Blackenstein* 5 and 10, *Bee Girls* 15, *The Clones* 5, 7, 13 and 19, *Hulk* 11 and 17.
- **§5.1, `modify` or `care` for a treatment with DNA.** *Blackenstein*: "new arms using his DNA solution". The same formula rejuvenates one patient and helps grafts heal in others; nothing says the genome changes. I coded `modify` for the rejuvenation and `care` for the grafts.
- **S6, one participant per will, when one body has two.** *Hulk*: the creature acts without David's control, yet Elaina calls it "an outgrowth of David Banner". I kept one participant and coded the creature's acts as `instinctive`.
- **`halt` by accident.** *Hulk*: McGee "knocks over chemicals that cause an explosion". It is an intentional act (snooping) with an unforeseen outcome, but the patient is a thing, so the lack of foresight cannot be recorded.
- **Killing or leaving in peril.** *Bee Girls*: Agar "leaves the mutated women to die in the explosions" that he caused. Rule 5.2 (declined `care`) and A3 (`damage`) both fit; I coded `damage`.
- **"Plans never carried out" or a project stopped.** *The Bees*: the gentler hybrid is being bred when the station burns. I coded `create`, `stopped`, with a product that never exists.
- **`expression` with no known agent.** *The Bees* 12: the validator warns about `not_applicable`; I left it, because nobody is known to have designed or predicted the change.

## (b) Values needed and not listed

- `relation`: kin other than parents and siblings (uncle and niece, *The Bees*). Proposed: `genetic_relative_of`.
- `relation`: colleagues of equal standing (David and Elaina, *Hulk*; Norman and Hummel, *The Bees*). Left out; no formal proposal.
- `act`: sparing someone (Eddie backs away from Winifred, *Blackenstein*).

## (c) Places where the sheet did not decide, most important first

1. *The Bees* 9 and 12: whether Norman's microwaves cause the final mutation. The sources leave it open, and it decides whether a scientist made the new species.
2. *The Clones* 18 to 20: Swafford dies, then "a Swafford clone (or the original)" kills Appleby. I used a separate participant with a contested origin.
3. *Hulk*: David and the creature as one participant or two.
4. *Bee Girls*: Harris is transformed, but nobody says by whom or when. I set `origin: altered` and coded no action.
5. *Bee Girls* and *Blackenstein*: `instinctive` or `intentional` for altered people who are driven to kill.
6. *Bee Girls*, `access`: the women's consent is not stated, so `imposed` could not be shown.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

Taken from clock readings between works; *Bee Girls* and *The Clones* share one reading, split evenly.

| Work | Minutes | Actions |
|---|---|---|
| tt0069795 Blackenstein | 2.5 | 19 |
| tt0070222 Invasion of the Bee Girls | about 2 | 15 |
| tt0071336 The Clones | about 2 | 20 |
| tt0076190 The Incredible Hulk | 1.5 | 17 |
| tt0075620 The Bees | 1.5 | 18 |

Procedure: the `central_conflict` of each work was written before its actions and not changed afterwards.
