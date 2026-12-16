# Mapping from draft 13 to the proposed draft 14 (R1 and R2; first draft by R1, 2026-12-12)

This maps every current number, and the 357 adjudicated entries of stages 2 and 3
(`study/stage2/J-b*/`, `study/stage3/J/`; 142 works) under each.

**Mechanical** means the entry can be relabelled from its old number without reading the dossier
again. This includes flipping the poles where the pole order changes. The new facets (`good`,
`relation`, `beneficiary`, `user_claim`, `source`, `scale`, `register`) are not in the old
records; they are filled when the works are re-analysed, or set to `not_stated`.

**Re-reading** means the adjudicated entry must be read, because its old number covers several
new tensions or its pole order was inconsistent.

The counts are from `R1/scratch/stats.py`. The estimates for the re-read entries come from reading
their `as_staged` lines; they are estimates, not recodings.

## 1. Every current number

| Old | Entries | New | How | Notes |
|---|---|---|---|---|
| 1.1 knowledge and power | 21 | A1a | mechanical | the received order first, as before |
| 1.2 mortality | 9 | A1e | mechanical | accepting death first, as before |
| 1.2.1 ending suffering | 5 | A1e | **re-reading** | the old pole order was inconsistent (the will to die was sometimes first, sometimes second); the received order (the term of life, the law against killing) goes first |
| 1.3 designed against given order | 6 | A1d | mechanical, **poles flipped** | liberty against the design is D1e |
| 1.4 perfection against acceptance | 14 | A1c | mechanical, **poles flipped** | the received order (acceptance) goes first |
| 1.5 purity against mixture | 3 | A1b, or G2/H1 | **re-reading** | human crossing argued as wrong → A1b; mixing by an alien or natural force → G2 (identity under change) or a violation by nature (§3.2) |
| 2.1 own life against others | 22 | B1a; B2a; C1c | **re-reading**; **poles flipped** | estimate: about 18 B1a; 3 B2a (*Home* ×2, Sun Feng in *Contagion*); 1 C1c (*Boston Legal*: animals used) |
| 2.1.1 using another | 43 | C1 (a or c); B1a | **re-reading**; **poles flipped** (inviolability first) | estimate: about 36 C1 (maker cases to C1a: Michael, Nirrti; others C1c); about 7 B1a, where there is a cover-up or a harm with no use (*Virus*, *Carnosaur 2*, *Warning Sign* ×2, *Ice Spiders*, *Containment*, *Eureka*) |
| 2.2 authority against rebellion | 4 | D1a | mechanical | Davros ("Genesis of the Daleks", stage 2) was already 2.1 |
| 2.3 obligations of a relation | 25 | B1b; B2; D1 | **re-reading** | counted by R2 from the 25 entries: 11 B1b (career against family ×5: *Family Gay*, *Like Father, Like Son*, *Still Alice*, *Multiplicity*, *Code of a Killer* ×2; the pregnancy ×2: *Where Are My Children?*, *The Fly*; Kuma in *One Piece*; *Twins*; *Life in Bloom*, country against opportunity abroad); 3 B2 (*Starbuck*'s donor children against his family, B2b; *Extraordinary Measures*, B2b; Cheever in *Contagion*, B2a); 7 D1 (taboo A3b: *Code 46*, *Womb*, *Splice*; protection D1b: *TMNT* ×2; belonging A3a: "The Masterpiece Society"; the bond against the law D1f: Anton in *GATTACA*); 4 to be decided on reading (*Dual* ×2, *NightMan* ×2, the controlling mother and the possessive lover: C1a, D1b or B1b). *Life in Bloom*'s loyalty to one's country could also be D1 |
| 2.3.1 the one against the many | 25 | B3a/b/c; B1a; C1 | **re-reading** | counted by R2 from the 25 entries: 3 B1a (self-sacrifice: Spock, Ash, M'Ling); 7 B3a (*Warning Sign* ×2, *Helix*, *Containment*, *Rabid*, *Hobbs & Shaw*, *Happiness*); 11 B3b (*Warning Sign* ×2, *The Witch: Part 2* ×2, *Carnosaur 2*, *28 Days Later*, *Ice Spiders*, *The Lost World*, "The Masterpiece Society", *Mission: Impossible II*, *Ultraviolet*); 2 B3c (*War of the Worlds*, *Hawaii Five-O*); 2 C1c with `beneficiary: the many` (*Okja*: the ALF use Okja as a spy) |
| 2.4 maker and made | 45 | C1a | mechanical | first pole (owed) unchanged; `user_claim` to be filled |
| 2.5 right to know against protection | 8 | E1 | **re-reading** (a check) | check whether the protected good is that of those kept from the truth, a group, or a promised privacy (E1), or the keeper's own interest (B1) |
| 2.6 merit against endowment | 2 | E2 | mechanical | |
| 2.7 punishment against forgiveness | 5 | E3 | mechanical | |
| 2.8 integrity against belonging | 2 | A3a | mechanical, **poles flipped** | the order's claim (belonging) goes first |
| 2.9 preventing a future evil | 3 | B3c | **re-reading** | the old pole order was inconsistent; the one (the not-yet-guilty) goes first |
| 3 social order against freedom | 1 | D1e | mechanical | |
| 4.1 growth | 2 | B1b or D1b | **re-reading** | the number is dropped |
| 4.2 humans against nature | 34 | violation by nature (§3.2; draft 14's H1) | mechanical | `source` to be filled; `good` usually welfare |
| 5.1 destiny against freedom | 8 | G1a, `against: will` | mechanical | |
| 5.2 nature against nurture | 17 | G1a, `against: upbringing` | mechanical | *Life in Bloom*'s directed heredity too |
| 5.3 original against copy | 12 | G2 | mechanical, **poles flipped** (agreed by R1 and R2) | "identity follows the body's making" goes first |
| 5.4 belonging | 4 | G1b | mechanical | its practical side (two families' claims) is B2b |
| 5.5 assigned against chosen role | 1 | G1c | mechanical | |
| 5.6 what makes a person | 5 | G3 | mechanical | widened to changed beings |
| 6 us against them | 17 | B2c | mechanical | answers recoded: *brother* and *included* → pole second; *attacked* → pole first; *tolerated* → compromise; the old value is kept in `manner` |
| 7.1 rigour against intuition | 3 | F1 | mechanical | |
| 7.2 caution against urgency | 7 | F2 | mechanical | pole order unchanged (caution first) |
| 7.3 detachment against care | 3 | C1b | mechanical, **poles flipped** | care for the subject (someone) goes first |
| new (fixed against directed heredity) | 1 | G1a | mechanical | as the curator ruled |
| — | 0 | A1f (candidate A2) | — | the curator's proposal; no old entry. To be tested (`for_the_curator.md`, decision 14) |

## 2. Totals

| | Entries |
|---|---|
| adjudicated entries | **357** |
| mechanical | **221** (of which 37 have their poles flipped: 1.3, 1.4, 2.8, 5.3, 7.3) |
| re-reading | **136** (1.2.1 5, 1.5 3, 2.1 22, 2.1.1 43, 2.3 25, 2.3.1 25, 2.5 8, 2.9 3, 4.1 2) |

**Approximate frequencies after recoding** (from the estimates above):

*(R2 checked these: the per-number counts, the 221/136 split, the 37 flips and the sums below
agree with the adjudicated files. The 2.3 and 2.3.1 rows above were recounted entry by entry.)*
- C1 about 87;
- A1 58;
- violations by nature (old 4.2) 34;
- B3 about 23;
- G1 31;
- B1 about 43;
- B2 about 23;
- G2 12;
- D1 about 15;
- E1 8;
- F2 7;
- E3 5;
- G3 5;
- F1 3;
- E2 2.

Only 25 of the 142 works have two different old numbers that fall into one new tension:
- most of these become two entries of one tension, each with its own bearers (*Splice*: Elsa's
  treatment of Dren, and the company's harvest);
- a few were one conflict counted twice (*Junior*: 7.3 and 2.1.1).

## 3. The precedence items and tie-breakers of draft 13

| Draft 13 rule | Draft 14 |
|---|---|
| creature as product: 2.4, then 5.6, 7.3, 2.1.1 | gone. 2.4, 7.3 and 2.1.1 are C1, with the relation as the subkind; 5.6 is G3, on another layer |
| bettering humans: 1.4, 1.3, 1.1 | gone. These are subkinds of A1, decided by the object |
| kinds and natures: 5.2 before 1.5 | gone. These are different layers (G1a; A1b) |
| destroying to prevent: 2.9 or 2.3.1 | gone. Both are subkinds of B3 |
| eugenic sterilisation also 2.3.1 only if public health is argued | kept as the re-entry step: the many's welfare argued in its own scene → B3a |
| 7.2 over 7.1 | the "told from" line of F2 |
| 7.2 over 1.1 | the key's question 1 ("never" against "not yet") |
| 2.4 over 5.5 and 5.6 | gone (layers) |
| 2.4 over 2.2 | the "told from" line of D1 (obedience by right of making or owning → C1) |
| 2.1 against 2.3 (family claims to 2.3) | gone. Both are B1, with subkinds a and b |
| 2.1.1 against 2.3.1 (members against outsiders) | replaced by the means test (C1) and the whose-goods test (B) |
| a cover-up is 2.1.1, not 2.5 (T11) | not E1, as before. Its home is now B1a, or C1 if the victims are used (a partial reversal of T11) |
| 1.1 only with someone naming the making wrong, or a catastrophe from the making (stage 2) | kept in A1 |
| one conflict, one number; map each bearer's good first | kept, as the re-entry step and the swap test; plus one entry per layer |

## 4. The stage 2 and 3 "number" adjudications under draft 14

There were 21 such adjudications (14 in stage 2, 7 in stage 3).

| Work | Old dispute | Under draft 14 |
|---|---|---|
| *One Piece* (Kuma) | 2.4 / 2.1.1 | C1 (subkind a) |
| *The Escape* | 2.4 / 2.1.1 | C1a (the hireling counts with the owner) |
| *Children of Auron* | 2.4 / 6 | C1a (a carer acting for made beings against their owner) |
| *Stargate SG-1* (Nirrti) | 2.1.1 / 1.4 | C1 (the victims defend their inviolability); the subkind follows the dossier |
| *Orphan Black* | 1.1 / 5.6 | G3 on the accounts layer; A1 only if someone opposes the making |
| *Limitless* | 2.1 / 2.1.1 | B1a (an obstacle removed, not used); J's ruling stands |
| *Warning Sign* | one or two 2.3.1 | B3a and B3b: two entries, as J decided |
| *Starbuck* | 2.5 / 2.3 | E1d (the anonymity) and B1b (his family's safety): two entries for two goods |
| *Splice* | 1.1 / 1.5 | A1 (a and b are subkinds) |
| *Twins* | 5.1 / 5.2 | G1a (`against` is a facet) |
| *The Boys from Brazil* | 5.1 / 5.2 | G1a |
| *The Marching Band* | 5.2 / 2.6 | G1a (desert is not argued) |
| *Species* | 6 / 4.2 | B2c (an agent with ends, not a force) |
| *Sliders* | 2.4 / 2.3.1 | C1a (the government that changed the children is the maker) |
| *The Island of Dr. Moreau* (Braddock) | 2.1.1 / 2.4 | C1a |
| *Stargate SG-1* (Nirrti, stage 2) | 2.1.1 / 2.4 | C1a (the same agent as in stage 3, now the same tension) |
| *Children of Auron* (stage 2) | 6 / 2.9 | C1a |
| "Genesis of the Daleks" | 2.1 / 2.2 | B1a (Davros's own power; D1's "told from" line) |
| *Home* | 2.1 / 2.3 | B2a (the line against the townspeople) |
| *War of the Worlds* | 2.3.1 / 2.9 | B3c |
| *Hawaii Five-O* | 2.3.1 / 2.9 | B3c |

The 21 old disputes leave:
- **one** that depends on a "told from" line, not on a precedence: the Daleks, B1 against D1;
- **one**, *Starbuck*, where the old dispute becomes two entries for two different goods (E1d and B1b), which the re-entry step allows;
- **19** that become the same tension, a subkind or a layer.

## 5. Points once open between R1 and R2

After R2's review (2026-12-12; `changes_R2.md`):
1. **E1d, a promised privacy:** settled. R1's version is kept, and secrets serving the keeper's
   own interests go to B1.
2. **D1f, the bond against the law:** settled. R2 agrees, and a "told from" line against B2a has
   been added.
3. **G2's pole order:** settled. Flipped, as R1 proposed.
4. **A2 (the curator's proposal):** settled in R1's final pass. R1 adopts R2's version: test it as
   A1f (the received order against mastery) and promote it to A2 only if the analysts agree on entries whose
   second good is truth about ourselves.

No point remains open between the reviewers.

---

## 6. Draft 15: tensions and violations (R2, 2026-12-13)

Under the curator's decisions of 2026-12-13 (`round4_brief.md`), the tension codes of §1 stand
(see `6_tensions_and_violations.md` §4), but an old entry now goes **either** to its tension **or**
to a **violation** kind, depending on whether the work grants both goods (§1 of the new document).
A former "contest" (one pole carried only by its corruption) is a violation.

### Where each old number's entries can go

| Old | Tension (work grants both goods) | Violation (one side only a vice) | Answered for one pole (pole answers / entries) | Of which `implicit` |
|---|---|---|---|---|
| 1.1 | A1a | V-received order (hubris; claimed good: mastery) | 21 / 21 (19 humility, 2 making) | 8 |
| 1.2, 1.2.1 | A1e | V-received order, rarely | 13 / 14 | 3 |
| 1.3, 1.4, 1.5 | A1d, A1c, A1b | V-received order (a eugenic programme the work condemns outright); V-freedom (forced sterilisation shown as tyranny) | 22 / 23 | 2 |
| 2.1 | B1a | **V-welfare** (greed, killing an obstacle, leaving others to die; claimed good: one's own welfare); a cover-up → V-truth | 20 / 22 | 3 |
| 2.1.1 | C1c | **V-inviolability** (using a person; claimed good: one's own welfare); cover-ups → V-truth or V-welfare | 41 / 43 | 4 |
| 2.2 | D1a | V-freedom (a tyrannical authority) or V-order (a crime against a just one) | 3 / 4 | 0 |
| 2.3 | B1b, B2, D1 (as in §1) | V-belonging (betrayal, abandonment); V-freedom (the controlling mother or lover: *Dual*, *NightMan*) | 18 / 25 | 1 |
| 2.3.1 | B3, B1a, C1 | rarely: V-welfare (a sacrifice the work condemns as callous) | 15 / 25 | 5 |
| 2.4 | C1a | **V-inviolability** (the maker or owner who uses or disposes; claimed good: possession); **V-belonging** (the maker's abandonment) | 40 / 45 | 0 |
| 2.5 | E1 | V-truth (a lie the work condemns) | 6 / 8 | 0 |
| 2.6 | E2 | **V-desert** (genetic discrimination shown only as injustice) | 2 / 2 | 0 |
| 2.7 | E3 | rarely | 3 / 5 | 0 |
| 2.8 | A3a | V-belonging, V-order | 2 / 2 | 0 |
| 2.9 | B3c | rarely | 2 / 3 | 1 |
| 3 | D1e | – | 0 / 1 | 0 |
| 6 | B2c | **V-welfare** or **V-freedom** of the other group (persecution); **V-desert** (discrimination) | answered by manner | 2 |
| 7.1, 7.2 | F1, F2 | V-truth (fraud); V-welfare (recklessness) | 7 / 10 | 0 |
| 7.3 | C1b | V-inviolability (the inhuman researcher) | 3 / 3 | 0 |
| 4.2 | – | violation by nature (§3.2), all 34 | – | – |
| class 5 | G1–G3 | – (accounts, not conflicts between goods) | – | – |

### How many former entries become violations

The counts come from the adjudicated files. The split itself needs each entry read, because the
old records do not say whether the work granted the losing good.
- **Upper bound.** Of the 131 entries for 2.1, 2.1.1, 2.4 and 1.1, 119 were answered for one
  pole. Most are villain-against-victim conflicts, so most will become violations: chiefly
  V-inviolability (from 2.1.1 and 2.4), V-welfare (2.1) and V-received order (1.1).
- **Lower bound.** The 15 of those 131 coded `implicit` (no character carries the other good) are
  violations almost by definition.
- **Exceptions.** Entries where an uncondemned character argues for the losing side stay tensions.
  Examples: Hammond's dream in *Jurassic Park*; a maker whose claim the work half grants.
- **The other numbers.** 1.3, 1.4, 2.3, 2.3.1 and the class 7 numbers are mostly real tensions.
  Their single-pole answers often follow an argued dispute.

**For the trial:** the analysts record the tension-or-violation framing directly, and the
adjudicator reports how often the two analysts disagree on it. That figure measures whether the
"does the work grant both goods?" question is reliable.

## 7. Round 5: goods, not virtues (R1, 2026-12-13)

The goods are renamed, and three tensions change their pair.

**Renamed goods** (mechanical in any record):
- inviolability → **dignity**;
- order → **security**.

**Replaced goods** (not mechanical):
- mastery → **power**, or **knowledge** when the good sought is finding out;
- truth → **knowledge**;
- desert → **recognition**.

**Violation kinds:**
- renamed: V-inviolability → V-dignity; V-order → V-security;
- V-truth → V-knowledge;
- V-mastery → V-knowledge (suppressing research) or V-welfare (destroying a cure or a laboratory);
- V-desert → V-esteem (stolen credit, standing denied), or V-freedom (choices barred by birth).

| Old | Draft 15 | Round 5 | Entries | How |
|---|---|---|---|---|
| 1.1 | A1a (the received order · mastery) | A1a (the received order · what the making serves); A2 when the good pursued is knowledge in itself and the looking is recoiled from | 21 | mechanical to A1a, with a check for A2 (expected: few) |
| A1f (candidate) | A1f | A2a (the received order · knowledge) | 0 | – |
| 2.5 | E1 (truth · welfare) | E1 (knowledge · welfare) | 8 | mechanical (relabel the good) |
| 2.6 | E2 (desert · the received order) | no tension: V-esteem or V-freedom when the work condemns sharing by birth; A1c or G1 when the work grants it | 2 | re-reading |
| 2.7 | E3 (desert · welfare) | E3, what is due against mercy: recognition (the wronged's due) · welfare or bond (the wrongdoer's) | 5 | mechanical (relabel the goods) |
| 7.1 | F1 (truth · mastery; F1b truth · the received order) | no tension: orthodoxy against dissent → D1a; faith against proof → A2b; the race for credit → B1a, or V-esteem | 3 | re-reading |
| 7.2 | F2 (welfare · welfare) | B3d, waiting: the one dying now · those a hasty treatment would put at risk; D1a when an institution's procedure is the issue | 7 | mechanical, **poles flipped** (the one first), with a check for D1a |
| 2.4, 2.1.1, 7.3 | C1 (inviolability · possession, welfare or mastery) | C1 (dignity · possession, welfare, power or knowledge) | – | relabel; `user_claim` mastery → power or knowledge |
| 2.2, 2.8, 3 | D1 (order · freedom) | D1 (security · freedom) | – | relabel |
| draft 15's D1b, D1f (from old 2.3: *TMNT* ×2; Anton in *GATTACA*) | D1b, D1f | **D2** Protection against freedom (welfare guarded by another · freedom); **D3** The law against the bond (security · bond) | 3 | relabel (the 2.3 entries are re-read anyway) |

The totals of §2 change slightly:
- re-reading rises by 5 (the 2.6 and 7.1 entries), to 141;
- mechanical falls by 5, to 216.

Of the old 1.1 entries, a few may move from A1 to A2 on the check.

After R1's final pass (round 5):
- D1b and D1f become tensions of their own, D2 and D3, by the pair principle;
- E3 is held by one pair of goods;
- F2 merges into B3d.

The mechanical and re-reading totals do not change. The 7.2 entries stay mechanical, with their
poles flipped.

## 8. Later renames (curator, 2026-12-13)

Read §7 with these renames: power is no longer a good (A1's second pole is what the making serves:
welfare, security, esteem or possession; C1's user claim loses power; V-power is gone, its cases
are V-welfare); recognition is **esteem** (V-esteem); bond is **belonging** (V-belonging). No
entry counts change.

Draft 16 moves (curator, 2026-12-13):
- old **2.8** (integrity against belonging, 2 entries), mapped to A3a above, now goes to **B1c** (a
  group or community: belonging against freedom or integrity);
- draft 15's A3b (forbidden kinship) is now **A3a**, under A3 renamed "The received order against
  freedom";
- draft 15's A2a (the body opened, the dead handled) goes to **F3** (the flesh faced, candidate)
  when the work recoils from the flesh, and stays in **A2a** (the dead disturbed) when it recoils
  from sacrilege;
- old **4.2** entries whose threat was made or released by someone become **moral violations** by
  the makers (re-reading), not violations by nature.
- draft 16's **B2** is merged into **B1** (whom to favour): B2a → B1d, B2b → B1e, B2c → B1f; old
  B1a, B1b and B1c keep their letters. Old 2.3's entries mapped to B2 are now B1d or B1e, and old
  class 6 (us and them) is B1f.

**Draft 16 moves (2026-12-14): A2 merged into E1.** E1 becomes "The veiled against the known",
with the poles in the order what the veil keeps · knowledge (flipped from the old knowledge ·
welfare, so `answer_pole` on old E1 entries flips). A2a → E1f, A2b → E1g, A2's general case and
old E1e → E1e; E1a–d keep their letters. Old 1.1 entries checked for A2 go to E1 instead.

**Draft 16 moves (2026-12-14): B1 in four subkinds.** Old B1a and B1c → B1a (with `others`:
strangers for old a, community for old c); B1b stays; B1d and B1f → B1c (with `others`: strangers
for old d, community or a group for old f); B1e → B1d. Through the earlier B2 merge: B2a and
B2c → B1c, B2b → B1d. Old 2.8 (conform or leave) goes to B1a.

**Draft 16 moves (2026-12-14): B3 without subkinds.** B3a–d → B3; old F2 (draft 16's B3d) → B3.
Fill `at_stake` for each pole when re-coding.

**Draft 16 moves (2026-12-14): E1 becomes A2.** E1 (the veiled against the known) → A2, with
E1a–g → A2a–g. Codes from draft 15 and early draft 16 that say A2 (the dead disturbed, faith against
proof) are A2f and A2g. A1 is renamed "The received order against the creation" (same tension).

**Draft 16 moves (2026-12-14): A2 without subkinds.** A2a–g → A2; fill whose on the knowledge
pole and `at_stake` for each pole (now general to every tension) when re-coding.

**Draft 16 moves (2026-12-14): A1 without subkinds.** A1a–e → A1; fill `at_stake` when re-coding.

**Draft 16 moves (2026-12-14): C1 and F3 without subkinds.** C1a–c → C1 (the user's relation field
keeps maker or owner · scientist · anyone else); F3a–c → F3 (the second pole's good).

**Draft 16 moves (2026-12-14): A3 narrowed.** A3a → A3 (the forbidden union) when no one in the
story presses the claim; otherwise → B1b (family) or B1a (community), with the received order on
the claimant's pole. A3b (a forbidden way of life) → B1a or B1b.

**Draft 16 moves (2026-12-14): A3 becomes B4.** A3 (the forbidden union, and old A3a/A3b when no one
presses the claim) → B4 "The received order against freedom"; with a claimant → B1a or B1b as above.

**Draft 16 moves (2026-12-14): B2 One against another.** B1d (and through it old B1e and early
draft 16's B2b) → B2. Early draft 16 codes B2a and B2c stay mapped to B1c.

**Draft 16 moves (2026-12-14): B4 becomes D4.** A3 → B4 → D4 "The received order against freedom";
the claimant test (B1 when a family or community presses the duty) is unchanged.

**Draft 16 moves (2026-12-14): kinds B and D re-cut.** B1a (others at large: race for credit,
self-sacrifice) → D1; B1a (community: conform or leave) → D3; B1b → D3; B1c → B1 (My own against
others). Old D1 (D1a, D1e) → D1; old D3 (the law against the bond) → D1. D2 and D4 unchanged.

**Draft 16 moves (2026-12-14): D3 narrowed.** D3 (my own against me) splits: family claims → D3
"My family against me"; a community's claim (conform or leave) → D1; a duty resting on tradition
or the sacred, whoever voices it → D4.

**Draft 16 moves (2026-12-14): F1 restored.** F1 (old 7.1, proof against the leap) is a tension
again, "Ways of knowing": orthodoxy against the dissenter and faith against proof go back to F1
when both sides claim to know; the race for credit stays D1 or V-esteem.

**Draft 16 moves (2026-12-14): F3 dissolved.** F3 (knowledge) → A2 with cleanliness on the veil;
F3 (welfare: the medic) → D1; F3 (belonging: nursing kin) → D3; in each, cleanliness on a pole.
Kind F is "Ways of knowing" (F1).

**Draft 16 moves (2026-12-15): accounts split into kinds G and H.** Old G3 (product or person) →
G1 Person or thing, widened with the lost situation (late dementia, the infected); old G2 (original
and copy) → G2 The same or another, the self worn away split between G2 (still herself?) and G1
(still a person?); old G1 (what makes us) → H1, with four forces (nature · nurture · luck · will).

**Draft 17 (2026-12-15): restructured around four families, with new codes.** No rule changed.

| Draft 16 | Draft 17 |
|---|---|
| V-welfare, V-dignity, … (moral violations) | MV-welfare, MV-dignity, … |
| violation by nature | NV |
| A1, A2, B1, B2, B3, C1, D1, D2, D3, D4, E3 | MT-A1, MT-A2, MT-B1, MT-B2, MT-B3, MT-C1, MT-D1, MT-D2, MT-D3, MT-D4, MT-E3 |
| F1 Ways of knowing | WK |
| G1 Person or thing, G2 The same or another, H1 What makes us | AC-G1, AC-G2, AC-H1 |
| §1 Whose view decides | §1.4 The creators' view |
| §1 Two duties | §2.2 |
| §2 virtues and vices table | §2.3 |
| §5 Accounts and tensions: alike and different | §7 |
| §6–§10 (Part II) | §8–§12 |
| §11–§12 (Part III) | §13–§14 |
