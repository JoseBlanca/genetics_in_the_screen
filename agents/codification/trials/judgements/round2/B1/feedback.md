# Feedback on judgements sheet B (coder B1, round 2)

12 works coded. Overall the sheet was usable: the decision key (J1–J6) and the carry table (§4) work as rules, and the direction key (D1–D7) and appendix settled most directions. In use it felt about right in length. The core (§0–§11) plus the appendix is fine for one read; what slowed me down was hunting for exceptions not written in the sheet (below). The format file's example helped a lot.

## Where the sheet was unclear or forced a choice

1. **Carry-over from `compromise` and `open` answers onto protagonists (§4 row 3, §5).** With an MT answered `compromise` or `open`, every bearer, act and cited element of the winning-ish side gets `contested`, even the protagonist the work plainly endorses, and even the idea the story bears out.
   - *Lilo & Stitch* (MT-B3 `compromise`): Lilo, Nani, the ohana idea (IO, `borne_out: yes`), the adoption (7), Stitch's ohana plea (16) and the relation `LI rearing_parent_of ST` all came pre-filled `contested`. I overrode all six to `endorsed`.
   - *Okja* (MT-C1 `open`, secondary): Mija came pre-filled `contested`. I overrode her to `endorsed`.
   - The §5 override table lists none of these cases. It needs one more row: "a protagonist, or an idea the story bears out, carried `contested` from a `compromise`/`open` tension whose other side the work does not make theirs → `endorsed`". The other fix is that a secondary entry should not carry onto a protagonist. Without either, coders will split on whether to override.
2. **An abstract participant cited on the pole that rejects it.** In *Creator*, PR (the cloning project) is cited on MT-A1's pole 1, the side that gives the cloning up. So the project itself carries `endorsed`, which turns the work's view upside down. I overrode it to `contested`, the same value as act 2. §4 should say that a practice or idea cited as the *object* given up does not carry the pole's value, or the input format should tell conflict coders not to cite it there.
3. **A redeemed MV violator who also bears an MT pole** (J2–J4). In *Lilo & Stitch*, Jumba is redeemed in MV-welfare, so that entry carries nothing (J4). He is also a bearer of MT-B3 pole 2, which carries `contested`. J2/J3 would carry `contested`; J4 sends him to J6 (judged). I judged him. The key should say which rule wins.
4. **`turn_after` when the redeeming act is not coded as the scientist's own action** (§10). In *One Piece* (Egghead), Vegapunk is redeemed because he secretly gave Bonney command of the Pacifista. That act only shows when Bonney uses it (35, her action). I used 35. The same problem came up with K in *Okja* (his remorseful rescue is not coded): I used `development` in the change. The sheet should say what to use when the act of repentance is not coded.
5. **The §8 "starting value" for a redeemed violator.** My reading: judge the violator on the acts the entry cites, then add a change. Examples: Silvia in *Orbiter 9*, Roland in *The Lost World*, Vegapunk, Jumba. This reading is in §8 but not in J4. A single sentence in J4 ("record the value over the cited acts, then a change") would make coders agree.
6. **Directions for forensic genetics** (D2, "a test used only to identify"). In *Code of a Killer*, a strict reading makes every element 0, so the work comes out `neutral` although it plainly celebrates the science. I gave the *discovery* of DNA fingerprinting (2) and the knowledge (KF) `1` as genetic research, and the forensic uses `0`. The sheet should say whether discovering a forensic method counts as D7 "knowledge so gained" or as D2.
7. **Alien or agentless genetic change and `intervention_outcome`** (§10). In *Annihilation* the only genetic acts are the Shimmer's, coded `modify`/`create` in the facts. Is that "genetic action" (so `negative`) or no intervention (so `not_applicable`)? I chose `negative` and added a doubt. The §10 text says "genetic actions", and its spirit says "intervention". Please pick one.
8. **Appendix A, "a scientist's acts that make, alter or study beings, also by a method that is not genetic".** It is unclear whether this reaches:
   - an expedition studying an alien change (*Annihilation* 6);
   - Saturn's Devil-Fruit and chemical experiments (*One Piece* 24);
   - Madame's Gallery, which studies the clones in order to argue *against* their use (*Never Let Me Go* 4).

   I gave 0, 0 and −1. An example of where the clause stops would help.
9. **Who counts as a "maker, sponsor or other practitioner" for a direction** (§9):
   - Headmistress Miss Emily (*Never Let Me Go*), who rears the donors but does no genetics. I gave her a direction.
   - Hammond in *The Lost World*: the maker, but shown only as repentant. "Maker usually 1" vs his renouncing; I gave −1.
   - Hunters and agents who capture products (Roland, Ludlow's team). I gave them no direction.

   The sheet should list who counts.
10. **Minimum set, "each action that ends a participant's story"** (§6). The facts do not mark these, so every coder will pick them differently. Two cases:
    - Participants with no significant ending (Hauser in *Forbidden World*, fate not stated).
    - Actions whose harm is real but has no coded outcome (Okja attacking Mija, 9). These fall outside the "harm outcome" rule.

    A facts field (or a script-computed list) would remove this source of disagreement.
11. **Scientists list when expertise changes mid-story.** Kathy becomes a clinician after act 8 (*Never Let Me Go*). Does she need a scientist record? I gave one. The format's check probably reads only the starting expertise.
12. **`weighs_people_first` for scientists who do no genetic work** (Malcolm and Harding, the *Annihilation* team). The script ignores them, but the sheet asks for a value. A `not_applicable` shortcut, or permission to skip them, would save time.
13. **MV `cited.violation` elements** (§4 note). "Judge from the facts (see `notes.md`)", but I was told not to open `notes.md`. So I judged them all from the facts (PR, PX, PW, KE, KN, KN1). If `notes.md` holds rules for this, they should be in the sheet.
14. **Units and carried participants.** In a series, a participant cited only in one unit's entries (Luffy, the Straw Hats) gets judged from the facts in the other unit. That follows from "run §2 once per unit", but a line saying so would help the checker and coders alike.

## Smaller points

- J5 "clearly departs" is the right bar, but every override I made was outside the four §5 rows. The rows read as a closed list even though the text says they are cases.
- §7: when the victim of an MV prevails or survives (*Okja*'s Nancy, Technogen), `fate_just: no` follows the rule "prevails → just no unless celebrated". It took me a moment to apply that to an antagonist who simply goes on, without any separate "escape". Worth an example.
- The format says fates name "entries used as evidence". Should entries that are only context be listed? I listed them when they bore on the fate.

## Time

The sheet was quick to apply once read. Most of the time went on the override and direction edge cases above, not on the rules themselves. *One Piece* (two units, 40 actions) took about three times as long as the other works.
