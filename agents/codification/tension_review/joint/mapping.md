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
| 1.1 knowledge and power | 21 | A1a | mechanical | the given first, as before |
| 1.2 mortality | 9 | A1e | mechanical | accepting death first, as before |
| 1.2.1 ending suffering | 5 | A1e | **re-reading** | the old pole order was inconsistent (the will to die was sometimes first, sometimes second); the given (the term of life, the law against killing) goes first |
| 1.3 designed against given order | 6 | A1d | mechanical, **poles flipped** | liberty against the design is D1e |
| 1.4 perfection against acceptance | 14 | A1c | mechanical, **poles flipped** | the given (acceptance) goes first |
| 1.5 purity against mixture | 3 | A1b, or G2/H1 | **re-reading** | human crossing argued as wrong → A1b; mixing by an alien or natural force → G2 (identity under change) or H1 |
| 2.1 own life against others | 22 | B1a; B2a; C1c | **re-reading**; **poles flipped** | estimate: about 18 B1a; 3 B2a (*Home* ×2, Sun Feng in *Contagion*); 1 C1c (*Boston Legal*: animals used) |
| 2.1.1 using another | 43 | C1 (a or c); B1a | **re-reading**; **poles flipped** (inviolability first) | estimate: about 36 C1 (maker cases to C1a: Michael, Nirrti; others C1c); about 7 B1a, where there is a cover-up or a harm with no use (*Virus*, *Carnosaur 2*, *Warning Sign* ×2, *Ice Spiders*, *Containment*, *Eureka*) |
| 2.2 authority against rebellion | 4 | D1a | mechanical | Davros ("Genesis of the Daleks", stage 2) was already 2.1 |
| 2.3 obligations of a relation | 25 | B1b; B2; D1 | **re-reading** | counted by R2 from the 25 entries: 11 B1b (career against family ×5: *Family Gay*, *Like Father, Like Son*, *Still Alice*, *Multiplicity*, *Code of a Killer* ×2; the pregnancy ×2: *Where Are My Children?*, *The Fly*; Kuma in *One Piece*; *Twins*; *Life in Bloom*, country against opportunity abroad); 3 B2 (*Starbuck*'s donor children against his family, B2b; *Extraordinary Measures*, B2b; Cheever in *Contagion*, B2a); 7 D1 (taboo D1d: *Code 46*, *Womb*, *Splice*; protection D1b: *TMNT* ×2; belonging D1c: "The Masterpiece Society"; the bond against the law D1f: Anton in *GATTACA*); 4 to be decided on reading (*Dual* ×2, *NightMan* ×2, the controlling mother and the possessive lover: C1a, D1b or B1b). *Life in Bloom*'s loyalty to one's country could also be D1 |
| 2.3.1 the one against the many | 25 | B3a/b/c; B1a; C1 | **re-reading** | counted by R2 from the 25 entries: 3 B1a (self-sacrifice: Spock, Ash, M'Ling); 7 B3a (*Warning Sign* ×2, *Helix*, *Containment*, *Rabid*, *Hobbs & Shaw*, *Happiness*); 11 B3b (*Warning Sign* ×2, *The Witch: Part 2* ×2, *Carnosaur 2*, *28 Days Later*, *Ice Spiders*, *The Lost World*, "The Masterpiece Society", *Mission: Impossible II*, *Ultraviolet*); 2 B3c (*War of the Worlds*, *Hawaii Five-O*); 2 C1c with `beneficiary: the many` (*Okja*: the ALF use Okja as a spy) |
| 2.4 maker and made | 45 | C1a | mechanical | first pole (owed) unchanged; `user_claim` to be filled |
| 2.5 right to know against protection | 8 | E1 | **re-reading** (a check) | check whether the protected good is that of those kept from the truth, a group, or a promised privacy (E1), or the keeper's own interest (B1) |
| 2.6 merit against endowment | 2 | E2 | mechanical | |
| 2.7 punishment against forgiveness | 5 | E3 | mechanical | |
| 2.8 integrity against belonging | 2 | D1c | mechanical, **poles flipped** | the order's claim (belonging) goes first |
| 2.9 preventing a future evil | 3 | B3c | **re-reading** | the old pole order was inconsistent; the one (the not-yet-guilty) goes first |
| 3 social order against freedom | 1 | D1e | mechanical | |
| 4.1 growth | 2 | B1b or D1b | **re-reading** | the number is dropped |
| 4.2 humans against nature | 34 | H1 | mechanical | `source` and `scale` to be filled |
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
- H1 34;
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
   A1f (the given against mastery) and promote it to A2 only if the analysts agree on entries whose
   second good is truth about ourselves.

No point remains open between the reviewers.
