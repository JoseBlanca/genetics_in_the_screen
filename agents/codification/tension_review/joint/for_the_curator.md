# The tension review: what changed and what you need to decide

Reviewers R1 and R2. First draft by R1, 2026-12-12; reviewed and revised by R2 the same day, then a final pass by R1 (`changes_R2.md`). No point remains open between the reviewers.

The proposed replacement for `6_tensions.md` is `proposed_6_tensions.md`, and every old number is
mapped in `mapping.md`. The reviewers' separate proposals and responses are in `R1/` and `R2/`.

## What changed, and why (one page)

**The problem.** The tension list grew by adding ideas one at a time, and each number was defined
by a different kind of thing:
- a pair of goods (1.1, 2.5);
- a relation between people (2.3, 2.4, 6);
- an object (1.2 death, 1.3 society, 1.5 kinds);
- a plot event (2.3.1 the rescue, 2.9);
- an opponent (class 4);
- a thesis about what we are (class 5).

When categories are divided by several principles at once, one conflict fits several numbers. No
precedence list can make them exclusive. Propp made this criticism of the folktale
classifications, and Dundes of the motif index. In this study the symptoms were:
- the growing precedence list;
- second numbers for the same good;
- number disputes that doubled in stage 3 (3 → 7);
- the same agent (Nirrti) ruled 2.4 in stage 2 and 2.1.1 in stage 3.

**The principle.** R1 and R2 reached it independently: **a tension is a pair of goods, each named
with whose good it is.**
- The same pair over a different object is a **subkind**.
- Everything else is a **facet** recorded on the entry, never a separate number: the relation
  between the people (maker and made, parent, state), the beneficiary, the event, the scale.
- A disagreement over a subkind is not a disagreement over the tension.
- Each pole names its good from a short vocabulary of ten (welfare, freedom, inviolability,
  possession, bond, order, the given, mastery, truth, desert), so that a validator can check the
  pairs.

**Three layers.** Conflicts between goods (what to do), accounts (what we are, old class 5) and
struggles (old 4.2) are recorded on separate layers. An entry on one layer is never a second number
for an entry on another, which removes most of the old collisions.

**The result.**
- 11 tensions in six kinds of goods, three accounts and one struggle, against 30 numbers.
- Your candidate on the body and its gore is tested as a subkind, A1f, and would become a 12th
  tension (A2) only if the trial supports it (decision 14).

**The main merges:**
- A1, the given against the made: the old 1.1–1.5, as subkinds by what is made or changed;
- C1, someone or something: the old 2.4, 2.1.1 and 7.3, with maker or owner, scientist, or anyone
  else as the subkind;
- B1, what is owed against one's own life: the old 2.1, the freedom cases of 2.3, and
  self-sacrifice;
- B2, partiality: the old class 6, and "my own before others";
- B3, the one against the many: the old 2.3.1 and 2.9;
- D1, order against freedom: the old 2.2, 2.8 and class 3, the protective parent and the taboo;
- G1, what makes us what we are: the old 5.1, 5.2, 5.4 and 5.5.

**What is dropped:**
- 4.1, growth: a divided self is the dilemma mode of any tension, and the hero's growth is a plot
  shape;
- 7.3, absorbed into C1;
- class 3, absorbed into D1.

**The precedence list is replaced** by an ordered key of seven questions about the goods, and by a
"told from" line in each tension. Of the 21 number disputes in stages 2 and 3, 19 become the same
tension; one depends on a "told from" line; and in one (*Starbuck*) the dispute becomes two
entries for two different goods.

**Recoding the 357 adjudicated entries:** 221 can be relabelled mechanically, 37 of them with their
poles flipped. 136 need their entry read, mostly the old 2.1, 2.1.1, 2.3 and 2.3.1.

**One finding:** 119 of 131 adjudicated entries (91%) for the old 2.1, 2.1.1, 2.4 and 1.1 were
answered for the same pole. The corpus mostly stages its tensions as good against a vice, which is
melodrama, rather than good against good, which is tragedy. Hegel, Bradley and Heilman draw that
line. The mode field cannot record it: 114 of those 131 entries are "opposition". Hence the
proposed `register` field.

---

## Your decisions

Each decision has a recommendation. The reviewers now agree on all of them.

1. **The principle and the structure.** Adopt the pair-of-goods principle, the three layers, the
   ten goods and the 11 tensions, as in `proposed_6_tensions.md`?
   *Both recommend: yes, after the trial (decision 15).*
2. **Proposed change 1 to your definition: symmetric tensions. Decided** (2026-12-13): the
   curator kept the definition's wording and added one sentence, "The two goods may be the same
   good held by different people (mine and another's, my own people and strangers, one person and
   many)."
3. **Proposed change 2: the goods. Decided** (2026-12-13): the goods come from the ten-good
   vocabulary, with the moral foundations as one source among several.
4. **Proposed change 3: register.**
   - Add that a tension may be staged as a collision (both goods given their due) or as a contest
     (one pole carried only by its corruption), recorded in `register` (`collision` ·
     `collision_remainder` · `contest`).
   - It never removes an entry; greed stays "the extreme" of a good, as you ruled.
   - `collision_remainder`, Williams's moral remainder, also settles the recurrent dispute between
     a pole with a cost and a compromise.

   *Both recommend: yes.*
5. **Family claims back into B1.** This reverses your stage 1 ruling that family claims are 2.3.
   - Your founding example (the cinema or my mother) is a family case, and the split caused
     disputes: *Multiplicity* cited under the wrong number, *Home*, Sun Feng, *Starbuck*.
   - B1a (others at large) and B1b (a bond) keep the distinction as a subkind.
   - Each reviewer first proposed the other's position, then conceded. On the merits, the drafted
     version is B1 with subkinds.

   *Both recommend: yes.*
6. **Forbidden kinship moves to D1d, a taboo of the order** (now A3b, tradition against freedom, 2026-12-13). Your ruling puts it under 2.3 as the
   relation's obligation against love. A taboo is a norm, not anyone's welfare.
   - The alternative is A1b, if you read the taboo as nature's order (Kass, Douglas).
   - The pole order is kept: the taboo first, love second.

   *Both recommend: D1d (now A3b).*
7. **The line between using and harming (C1 against B1).**
   - A being used as an instrument (harvested, tested, bred, owned) is C1.
   - A person removed as an obstacle, exposed to a risk or left to their fate is B1. This is Quinn's
     opportunistic against eliminative harm.
   - J's *Limitless* ruling and your "greedy villain" example stand.
   - An institution's cover-up becomes B1a unless its victims are used, which partly reverses T11
     (a cover-up was 2.1.1).

   *Both recommend: yes.*
8. **Possession as a good.** C1's second pole names the user's claim: possession (made, bred,
   bought, kept), advantage, or knowledge. This makes the old 2.4 a conflict between two goods in
   your strict sense (Curry et al.'s "respect for prior possession"; Locke). The `beneficiary` is
   obligatory on C1, so that "using one for the many" (*Never Let Me Go*) can be set beside B3.
   *Both recommend: yes.*
9. **A uniform pole order.**
   - The first pole is always the good that limits or is owed. In the accounts layer it is always
     "origin decides", which makes that layer a measure of genetic essentialism.
   - This flips the stored data for the old 1.3, 1.4, 2.1, 2.1.1, 2.8, 5.3 and 7.3.

   *Both recommend: yes.*
10. **Drop 4.1 (growth), 7.3 and class 3 as numbers;** add paternalism (D1b) and bond against bond
    (B2b). *Both recommend: yes.*
11. ***Starbuck*'s anonymity: E1d, "a promised privacy"** (settled between the reviewers).
    E1 keeps your current wording, "the keeper's legitimate privacy (a promised anonymity)". Any
    other secret that serves the keeper's own interests (money, the family's safety) is B1. R2's
    concern, that every secret would become E1, is met by that line. *Both recommend: yes.*
12. **D1f, the bond against the law (*Antigone*)** (settled). A person acting for a bond against an
    order is Hegel's paradigm collision, and it had no home in either first proposal (Anton in
    *GATTACA*, a family hiding a made child). A "told from" line separates it from B2a: defying
    the law as such is D1f; sacrificing the welfare of people outside is B2a. *Both recommend:
    add it.*
13. **G2's pole order** (settled). For "origin decides" to come first, G2's first pole becomes
    "identity follows the body's making (a copy is the person; a changed self is not)", the gene
    as the self. This flips the old 5.3 (12 entries, mechanically). *Both recommend: flip it.*
14. **Your candidate: the body and its gore.** Your words: "facing our own biological workings,
    our innards, the gore, is a problem for us, but it is us."
    - **Placement (both reviewers, after review):** test it as **A1f, the body opened and the dead
      handled**, a sixth subkind of A1. Promote it to its own tension, **A2 The veiled body
      against the faced body**, if the trial supports that.
    - **Why a subkind first.** Respect for the body's inside and for the dead (the duty Antigone
      dies for; Kass's repugnance; Miller) is a real good, the given as sanctity. What decides the
      placement is the good on the other side:
      - when the side that faces the body acts for **knowledge** (the anatomist, Victor, a
        dissection), the pair is the given against mastery. That is A1's pair, with a new object;
      - only when it acts for **truth about ourselves** (this is what we are, with no knowledge
        sought: Nussbaum's argument that disgust hides us from our animality) is the pair new.

      R1 first proposed A2 directly. R1 then accepted R2's argument: most examples are of the
      first kind, and telling the two apart in a scene is exactly what the trial must show.
    - **Mode:** Kristeva's abject holds both poles in one person, so a dilemma is likely. Shelley
      stages it as one: Victor is trained so that "a churchyard was to me merely the receptacle of
      bodies deprived of life", yet "often did my human nature turn with loathing from my
      occupation" (ch. 4).
    - **A strict presence rule:** someone must recoil from or protect the body or the dead, *and*
      someone must argue or act for facing it.
      - Gore as spectacle is horror's ordinary effect (Carroll's "art-horror") and does not count.
        Otherwise the subkind would inflate every genre work, as the old "defied" clause did
        for 1.1.
      - Neither do critics' words ("nauseating") or "how the work presents them" labels
        ("grotesque").
    - **Kept apart from neighbouring cases:**
      - revulsion at what is done to someone (vivisection: *District 9*) is C1;
      - a maker's disgust that becomes abandonment ("breathless horror and disgust", ch. 5) is
        C1a;
      - disgust projected onto a being or a group ("monster") is G3 or B2c;
      - whether we are *only* our bodies is an account, G2.
    - **Examples to test:** *Frankenstein*; *Flesh for Frankenstein*; *Silent Rage* (a genome "as
      beautiful ... as anything created by nature" / "as grotesque as anything created by man");
      *The Fly* (1986). Not *Alien: Covenant* (no recoil in the dossier) or *Antiviral* (bodily
      matter as a commodity, C1).
    - **What a search of the dossiers found:** of 1,714 dossiers, 187 contain anatomy or revulsion
      words. Most are critics' labels, harm to a being (C1), or corpses as material for making
      (A1a). Few record a character's recoil as a scene, and revulsion is a reaction, not an act,
      so the coding has no slot for it.

    *Recommendation (both):*
    - test it in the trial as A1f, recording the second pole's good (`mastery` or `truth`);
    - make it A2 only if the two analysts agree on the entries whose second good is truth;
    - if it proves rare, that is a gap in the dossiers as much as in the corpus; a `revulsion`
      reaction could then be added to the coding.
15. **The trial.** Re-run stage 3's 23 works blind under `proposed_6_tensions.md`, with two tension
    analysts and an adjudicator, and the new fields (`good`, `subkind`, facets, `register`). Report
    α by kind, tension and subkind, and the adjudications by issue, against stage 3 (presence α
    0.83; 7 number disputes; 30 adjudications). Expect:
    - number disputes near 0 at the tension level;
    - the residual disagreement to move to the subkinds and to the key's questions 5–7 (the means
      test, order or welfare, whose goods).

    Add a few works for A1f, such as *The Fly* (1986), *Flesh for Frankenstein* and *Silent Rage*.
    `pilot/tension_sheet.md` and `pilot/tension_format.md` must be rewritten first; the reviewers
    can draft them.

    *Both recommend: yes, before adoption.*

---

## After your decisions of 2026-12-13: tensions and violations (draft 15)

Drafted by R2, to be reviewed by R1. The new document is `6_tensions_and_violations.md`.
`proposed_6_tensions.md` is kept for the record.

**What changed:**
- **The definition** now includes your two decisions: the same good held by different people, and
  goods taken from the ten.
- **Violations are a second record.** A violation is one good against its violation, and there are
  ten kinds, one per good (V-welfare, V-freedom, V-inviolability, V-possession, V-bond, V-order,
  V-the given, V-mastery, V-truth, V-desert). Each entry records:
  - the good violated, the violator and the victims;
  - the good the violator *claims*, which ties the violation to its matching tension (hubris
    claiming mastery is A1 staged as melodrama);
  - centrality, by the same test as the tensions;
  - an outcome: defeated, prevails, redeemed or no_ending.
- **The `register` field is gone.** "Contest" entries are now violations. The moral remainder is
  kept as `remainder: yes` on a tension's `pole` answer.
- **Whose view decides.** The creators' view decides. A work that grants both goods stages a
  tension; one that shows a side only as a vice stages a violation. `framing_disputed: yes` notes a
  work that stages the dispute itself.
- **Tragedy and melodrama.** Hegel's line (good against good, or good against wrong) is the line
  between tension and violation. Heilman's line (a divided or a whole protagonist) is the mode.
  Crossing them gives four readings: tragedy, the tragedy of one-sided bearers, temptation and
  melodrama. They are not a field.
- **The document is lean:** definitions, and a couple of examples per kind. The "In the coding"
  lines stay in `proposed_6_tensions.md`, for the analysts' sheet.
- **The two goods of inquiry are absorbed into the ten.** Rigour is truth as a method, and caution
  is welfare as safety. F1 is truth against mastery; F2 is welfare against welfare (those put at
  risk against those dying now).
- **`mapping.md` §6** says where each old number's entries can go, as a tension or as a violation.
  It also gives the bounds on how many former entries become violations: at least 15 and at most
  119 of the 131 for 2.1, 2.1.1, 2.4 and 1.1.

Decisions 5–15 above remain open. They are marked in the new document, one line each, and listed in
its §7. A1f stays a candidate, as agreed.

**R1's review of draft 15 (2026-12-13).** R1 accepts the draft. R1's additions:
- violations record `torn` (the violator's hesitation shown), so that §1's table of tragedy and
  melodrama can be read for violations too;
- an implicit conflict in which the work grants the carried side nothing is a violation;
- the line between V-inviolability and V-welfare (using against harming), and short "In the
  coding" pointers for the violations;
- the Haidt examples of your definition are restored, restated with the ten goods.

One point is open between the reviewers: whether faith against proof still fits F1 once the
inquiry goods are folded into the ten.
