# How do stories resolve competing goods? (R007)

2026-12-30. Exploration with existing data: no new coding sessions, and v1, the codings, the shared logs and the manuscript were only read. Nothing here is a test planned beforehand.
The subtypes and the check of endings are the reading of one session (Claude), and no person has checked them. The scripts have not been code-reviewed.

## Answer

1. **"Stories accept knowing and reject transforming nature" does not survive.** What stories endorse is telling people the truth about themselves, mostly who their parents are. Only 4 of the 45 veiled/known entries concern a scientific finding or data, and 3 of those 4 are left open.
2. **The half about transforming nature survives with a condition.** Where a story takes both sides seriously, it sides with the natural order in 74 of 107 entries and with the making in 7. But the coding rules admit this tension mainly when somebody objects or a catastrophe follows.
3. **Compromise is the rarest of the three outcomes:** 48 of 556 entries, against 100 left open and 172 where one side is endorsed and a loss is shown.
4. **A sacrifice that the chooser is torn over is rarer still:** 38 entries in 32 works. The 172 must not be called "acknowledged sacrifices".
5. **Whether a loss is recorded depends partly on the rules,** most of all in implicit conflicts.

## 1. The v1 counts

`resolutions.py`; one row per entry in `entries.csv`.

- **556 entries confirmed,** in 269 of the 584 v1 works and 353 of the 790 storylines. They match v1's own table entry by entry. The other 315 works have no such tension.
- **From 556 to 524:** one entry has no ending (*tt1855325*), and 28 storylines answer the same tension in several entries, which removes 31 more. My 524 pairs equal `tension_storylines.csv` in every answer.
- **`differs` (20 pairs) is not indecision.** In 8 of them the story sides with one good in one conflict and with the other in another; 6 mix a compromise with a side. v1 puts them all in the undecided middle. 3 more pairs agree on the side but not on the loss, which v1 does not show.
- **Works not rated:** 15 entries in 11 works. Leaving them out changes no share by more than about one point.
- **`results/codings/conflicts.csv` is out of date** (152 entries, the first two rounds). Do not use it for this.
- **Long series weigh much:** 10 works hold 118 of the 556 entries. Giving each work one vote moves the overall shares by about 3 points at most.

**Rule versions.** The definitions of the answers, of the loss and of the natural-order threshold are word for word the same in all nine committed versions of the sheet. One rule changed on 2026-12-22: a sincere defence is enough to grant a side ("granted is not endorsed"). In the 404 entries coded after it, 40% of the sided ones record a loss; in the 152 before, 51%. The works differ too, so the cause is unknown.

## 2. Compromise, open, and a side with a loss

| | Entries | Works | What the code says |
|---|---|---|---|
| Side endorsed, loss shown | 172 | 110 | the winning side is made to bear the loss of the other good |
| Side endorsed, no loss recorded | 230 | – | everything else: absent, or not seen |
| Compromise | 48 | 38 | both goods are kept |
| Open | 100 | 74 | the work does not settle it |
| Tragic | 5 | 5 | both affirmed, both bearers ruined |
| No ending | 1 | 1 | the story stops first |

(A work can be in several rows.)

- **They are three different things, and v1's "undecided" joins two of them.** A compromise is an answer; an open ending is not. v1's figure should not be read as "undecided = dilemma".
- **An unresolved dilemma is rare.** Of the 100 open entries only 9 have one person torn between the goods (*Tuvix*: one life against the two merged in it). The other 91 are mostly disputes between people that the story does not settle.
- **A loss is only recorded when a side wins.** In compromises, open and tragic endings the field does not apply, so costs there are invisible. "No loss recorded" is a default, not a finding.

**How firm are the categories?**
- The two blind coders gave the same answer and loss in 300 of 338 entries that both had made (89%, kappa 0.86). But 154 further tensions were entered by only one of them: whether there is a tension at all is much less certain than its answer. Both coders are the same model with the same sheet.
- I read 64 endings, 16 of each main kind, with the code hidden: 43 agree (67%, kappa 0.56). My packets showed at most six scenes, so part of this is missing context.
- Compromises held best (12 of 16). Four of the 16 "open" read to me as a side with a loss, and four of the 16 "no loss" read as open. **The line between open and sacrifice is the weak one** (`endings_check.csv`).

## 3. By tension

Entries (`figure.svg`, `figure.csv`; the same by storyline and with one vote per work in `resolution_by_tension.csv`).

| First good / second good | Works | Entries | 1st, loss | 1st, none rec. | 2nd, loss | 2nd, none rec. | Compr. | Open | Tragic |
|---|---|---|---|---|---|---|---|---|---|
| Natural order / creation | 96 | 107 | 23 | 51 | 3 | 4 | 3 | 23 | 0 |
| Others / me | 80 | 105 | 51 | 20 | 2 | 14 | 6 | 12 | 0 |
| Dignity / use | 52 | 60 | 8 | 23 | 3 | 4 | 6 | 15 | 0 |
| Outsiders / my own | 44 | 58 | 9 | 19 | 5 | 4 | 13 | 6 | 2 |
| The one / the many | 51 | 57 | 3 | 11 | 19 | 5 | 6 | 11 | 2 |
| Veiled / known | 40 | 45 | 0 | 2 | 11 | 11 | 3 | 17 | 1 |
| Protection / freedom | 26 | 37 | 6 | 5 | 10 | 11 | 0 | 5 | 0 |
| Punishment / mercy | 28 | 31 | 1 | 1 | 1 | 23 | 3 | 2 | 0 |
| My family / me | 22 | 25 | 10 | 5 | 1 | 3 | 1 | 5 | 0 |
| One / another | 14 | 15 | 0 | 0 | 4 | 3 | 4 | 4 | 0 |
| Received / rival knowledge | 11 | 11 | 0 | 1 | 0 | 7 | 3 | 0 | 0 |
| Tradition / freedom | 5 | 5 | 1 | 0 | 1 | 3 | 0 | 0 | 0 |

Dignity / use has one more entry, without an ending. The last four rows are too small for any claim.

- **The one / the many is where endorsement and loss go together:** 19 of the 24 entries that side with the many show the loss.
- **Mercy is endorsed almost without a cost:** 23 of 24.
- **Compromise is most common between outsiders and one's own:** 13 of 58.

### Two contrasting cases for each

| Tension | One | The other |
|---|---|---|
| Natural order / creation | *Andover*: Adam gives up cloning his dead wife and accepts that he will not have her back (order, loss) | *My Zoe*: the mother clones her daughter; it ends with a girl who says her name is Zoe (creation, no loss recorded) |
| Others / me | *Tremors: Shrieker Island*: Burt gives his life to kill the Queen (others, loss) | *The Chameleon*: Mace stays with the aliens instead of finishing his mission (me, no loss recorded) |
| Dignity / use | *Seobok*: Gi-heon's own cure against the clone's life (dignity, loss) | *Z Nation*: Sun Mei's trials on Talkers for the cure (use, loss) |
| Outsiders / my own | *Baaz*: a grandmother shoots her grandson, the killer: "I have finished my own lineage" (outsiders, loss) | *The Omega Man*: hero and enemy both die (tragic) |
| The one / the many | *Neon Genesis Evangelion*: Shinji must kill Kaworu for mankind to live (many, loss) | *Tuvix*: one life against the two men merged in it (open) |
| Veiled / known | *Nemesis*: Anna is told that she was genome-edited, blames herself for the deaths and runs away (knowing, loss) | *Designated Survivor*: "I don't need to open it either. / I know you're my dad" (not knowing) |
| Protection / freedom | *Z Nation*: Teller at last lets his wife die, as she begged (freedom, loss) | *Dark Angel*: Brin's life put before her not going back to Manticore (protection, loss) |
| Punishment / mercy | *Unloved*: the boy accepts a guilty plea (punishment, loss) | *Chaos Theory*: Frank forgives, and the couple reconcile (mercy) |
| My family / me | *Sweet Tooth*: Birdie gives up her son to keep him safe (family, loss) | *The Fast White Mouse*: Zelda chooses Dobie over bright children (me) |
| One / another | *Suddenly Human*: Jono returns to the father who raised him (loss) | *The Other Son*: the two sons become friends (compromise) |
| Received / rival knowledge | *Zero Hour*: laboratory or faith (compromise) | *Prophecy*: mutagen or forest spirit; the laboratory evidence stands (received, no loss recorded) |
| Tradition / freedom | *The Identical*: the son leaves Bible college and gets his father's blessing (freedom, no loss recorded) | *Greystoke*: the return to the jungle over the inherited place (freedom, loss) |

## 4. Who decides: one person, several, or nobody

| | Entries | Works | Sided | With loss (95%) | Compr. | Open |
|---|---|---|---|---|---|---|
| Dilemma: one person torn | 104 | 75 | 84 | 38: 45% (34–55) | 10 | 9 |
| Opposition: each good has its people | 385 | 215 | 263 | 94: 36% (29–42) | 38 | 79 |
| Implicit: only one good has people | 67 | 57 | 55 | 40: 73% (60–84) | 0 | 12 |

Intervals redraw whole works.

- **The difference between dilemma and opposition is not established:** 10 points within the same tension, from −2 to 22.
- **The implicit figure is largely built in.** A good that nobody defends enters the coding only if its loss is shown as a loss. 25 of the 40 are one pattern: somebody gives up their life or happiness for others.
- Without implicit entries, 132 of 347 sided entries (38%) show a loss, instead of 172 of 402 (43%).

**Endorsing is not winning.** No field says who wins. As a proxy I took the coded fates of those who defend each good, in the 263 sided oppositions: those on the endorsed side end in death, loss or captivity in 49 and well in 53; 10 have both, and for 151 no fate is coded. A side can be endorsed and its defenders ruined.

## 5. Do the rules decide the pattern?

Partly. Four ways:

1. **The natural-order tension needs an objection, a catastrophe or a death to accept.** A making that nobody questions never enters. The table says how stories answer an objection, not how they see making.
   - The catastrophe rule alone is not the cause: where somebody voices the objection the order is endorsed in 50 of 75 and the making in 6; where only the consequences speak, in 16 of 21 and 0.
2. **Both goods must be taken seriously.** Otherwise the entry is a violation: 104 entries in 96 works condemn a breach of the natural order, and 221 entries in 187 works condemn hiding or falsifying knowledge. So one-sided stories condemn both. The contrast in the tensions is what is left after that split.
3. **Knowing as a step towards making is coded as making.** Inquiry that leads to intervention is therefore counted on the other side: finding something out is a stated aim in 42 of the 107 making entries. A clean "knowing against transforming" cannot come from these two codes.
4. **A secret kept for the keeper's own good is coded elsewhere** (a violation, if condemned). What stays under veiled/known is mostly a secret kept out of love, usually from the person concerned.

## 6. What is at issue in the two tensions

Definitions were fixed in `protocol.md` and the readings frozen (`frozen.sha`) before I joined them to the answers. **Not fully blind:** I had seen v1's totals and R005's summary, and I know many of the films. Unsure: 7 of 45 and 26 of 107, each with its alternative in `subtypes_a2.csv` and `subtypes_a1.csv`.

### Veiled / known: 45 entries, 40 works

| What there is to know | Entries | Knowing (with loss) | Not knowing | Compr. | Open | Tragic |
|---|---|---|---|---|---|---|
| Somebody's origins | 27 | 17 (9) | 2 | 1 | 6 | 1 |
| Another hidden fact | 11 | 4 (2) | 0 | 2 | 5 | 0 |
| A finding or data | 4 | 1 (0) | 0 | 0 | 3 | 0 |
| A diagnosis or risk | 3 | 0 | 0 | 0 | 3 | 0 |

- **The four on science** are *Tainted Blood* (publish a case of inherited violence?), *ReGenesis* (publish dangerous data?), *Jar City* (a national genetic database) and *A Discovery of Witches* (share creature genetics with other researchers?). Three are about publishing or sharing, and *Jar City* about collecting. **None asks whether to investigate nature at all.**
- **Privacy** is the ground in 6: 2 for knowing, 2 compromises, 2 open. Sparing somebody is the ground in 26.
- **Telling the public** is contested in 7, and 5 of them are open.

### Natural order / creation: 107 entries, 96 works

- **Acts:** making a being 23, altering a person 19, cloning a person 18, curing 14, choosing or designing a birth 11, escaping age or death 10, altering animals or crops 7, bringing back the dead 3, other 2.
- **Purposes:** healing 29, improving people 21, security 16, having or recovering somebody 15, one's own life 8, gain 4, understanding 3, other 11.
- **The order is endorsed whatever the act,** least when births are chosen (5 of 11, with 4 open). Healing does not redeem it: 19 of 29 side with the order and 2 with the cure.
- **The clearest pattern of sacrifice, noticed afterwards:** when the maker wants somebody back or a child, 10 of the 12 entries that side with the order show the loss. For all other purposes it is 13 of 62. *Womb*, *Oxalis* and *Andover* are of this kind.

### Inquiry against intervention

- **In v1 it cannot be answered.** The plan required 10 works on each side; inquiry has 4.
- **Cross-check with R005:** all 45 entries match its table. It puts 2 of them under "science or mankind"; my other 2 are under "a people". Both readings give the same picture.
- **In the comparison groups the contrast disappears** (medicine, naturalists, psychology and others; `other_store.py`; works also in v1 left out). Chosen after seeing the v1 result, and the samples differ:

| | Works | First good (not knowing, or the order) | Second good (knowing, or making) | Compr. | Open |
|---|---|---|---|---|---|
| Knowing, for science or mankind | 15 | 7 | 2 | 1 | 5 |
| Making | 43 | 26 | 10 | 1 | 8 |
| The same two, only with a scientist on the second side and an opponent: knowing | 13 | 7 | 1 | 1 | 4 |
| … making | 16 | 6 | 4 | 1 | 5 |

The columns count entries: 15, 45, 13 and 16. Here scientific inquiry fares no better than making.
- **R005 still stands:** in its blind reading of 100 works, finding out was never the main objection. That says stories seldom object to inquiry. It does not say that they side with it when it is contested.

## 7. For Act III

**Keep**
- Stories about genetics usually side with one good, and in about four of ten such cases they show what it costs.
- Where a story weighs the natural order against a making, it mostly sides with the order, also when the aim is to heal.
- People should be told where they come from, though often at a cost.
- As a lead: giving up the attempt to recover the dead is shown as a loss.

**Drop**
- "Knowing is accepted, transforming is not", and any use of the veiled/known tension as evidence about science.
- "Undecided" for compromise, open and tragic together.
- "Sacrifice" for every entry with a loss. Keep it for the 38 where the chooser is torn, or say "the story shows a cost".
- Any claim that inner dilemmas cost more than conflicts between people.

**Possible sentence:** "When these stories weigh a secret against the truth, the truth at issue is usually a person's own origin, and they tend to side with telling it; when they weigh the natural order against a new creation, they tend to side with the order. The two are different questions, and the first says little about scientific curiosity."

**Figure:** `figure.svg`. If only one panel fits, use B; it shows why the contrast fails.

## Files

`packets.py` (blind packets) · `protocol.md`, `subtypes_a1.csv`, `subtypes_a2.csv`, `frozen.sha` · `resolutions.py` → `entries.csv`, `resolution_by_tension.csv`, `resolution_by_mode.csv`, `subtype_answers.csv`, `figure.csv` · `figure.py` → `figure.svg`, `figure_subtypes.csv` · `reliability.py` → `reliability.csv` · `endings_packets.py` → `endings_key.csv`; `endings_check.csv` is my reading · `checks.py` and `other_store.py` only print. Seeds: 20261230. Run each with `uv run`.
