# Feedback, agent B2 (stage 3)

Works: *Orphan Black* (tt2234222), *Limitless* "Badge! Gun!" (tt4981310), *The Escape* (tt6078822),
*Bigfoot vs Krampus* (tt20562862), *TMNT: Mutant Mayhem* (tt8589698).

## 1. Per work

- **Orphan Black.** Five seasons in one Wikipedia-style dossier. I coded it as one arc, with 27
  actions; about half are protected. The hard parts were these. The dossier has no inline source tags
  (only header sources), so I could not tell whether "described as eccentric" counts as a sourced
  label. Several fates are not stated (Rachel, Westmorland, Coady). Several agents or purposes are
  missing: the Helsinki executions, Donnie killing Leekie, Cho's order to kill Kendall. And the
  ovary removal fits both `prevent` (the maker disabling its product) and `use` (taking organs).
- **Limitless "Badge! Gun!".** It was easy, except for one choice: a virus aimed at one man through
  a carrier, which also killed three others, can be `damage{biologic}` or a `free` of a pathogen
  (§2.3, last paragraph). The general's fate is not given, so `success` and his outcome stay open.
- **The Escape.** The dossier comes from a single Wikipedia source and says nothing of tone. The
  ending (the maker buys her clone back and takes "maternal custody") decides the whole portrayal,
  and nothing in the coding can tell whether it is warm or sinister. The *sale* of a made person
  has no act of its own.
- **Bigfoot vs Krampus.** Genetics is a background trait, so I had to choose between
  `prominence: subplot` and `mention`. The clone's fear of being replaced by a copy fits no motive,
  and the stance of someone who holds an idea he resents ("I am replaceable") is unclear. His death
  is only "presumed".
- **TMNT: Mutant Mayhem.** The heroes are made by an agentless accident (the ooze), so their
  creation points `0`. The retro-mutagen that saves the city is read as "reversing an alteration"
  (`−1`) under one worked reading and as "biotechnology as rescuer" (`+1`) under another. As a
  result the derived value is negative and my own reading is mixed.

## 2. Rules unclear, contradictory or interpreted

1. **`3_judgements.md` §4, the worked readings conflict on reversal therapies.** The list says
   "reversing an alteration to undo the work" is `−1`. The frame rule says "a biotechnology that
   ends a pandemic portrays the science as the rescuer". The TMNT retro-mutagen is both. The
   purpose question does not settle it either: the act ends a threat, and it does so by means of
   genetic technology.
2. **§4, the purpose question and rescues.** A rescue from a programme's captivity (TMNT action 10,
   *Orphan Black* action 15) is done "to free them" (`−1`) and also "for love, on the way" (`0`).
   Most escapes and rescues will split coders here.
3. **§3.4 against §4.** When a judgement changes during the story (Delphine, Helena), nothing says
   which value enters the tiers: the first, the last, or both.
4. **§2.3, "maker against its product" against `use`.** An institution taking its product's ovaries
   is a `prevent` by the maker rule and a `use` by "takes organs, eggs". The first-yes key
   (`prevent` at step 1) decides it, but the purpose is then lost from the act's name.
5. **§2.3, pathogens.** "The patient of a `free` of a pathogen is the exposed population" and "a
   `care` or `damage` done with a biological agent" overlap for a targeted release (Limitless).
6. **§1.1 / `1_foundations.md`, labels need a source tag.** Some dossiers (the qwen ones) tag
   nothing inline and list their sources in the header. Read strictly, no label in them is usable.
   Read loosely, every label is.
7. **§2.2, a subordinate who only executes is not coded.** This conflicts with S6 when the executor
   is a central named character (Helena as the Proletheans' assassin).
8. **`by_heredity` for an induced, accidental status.** A mutant hidden because he is a mutant
   (Splinter) is a case §2.4 does not cover: it speaks of inherited or designed natures only.
9. **S8 for a multi-season series.** The target is "15 for a serial"; a five-season series coded
   as one arc needs about twice that.

## 3. Vocabularies

- **Missing:** a purpose for ridding the world of a kind of being (`eliminate`: the Proletheans
  killing "abominations"); an act or purpose for **selling or buying a being** (The Escape); a
  motive for **remaining oneself / not being replaced** (the Bigfoot clone); a `kind` for
  legendary creatures (Bigfoot, Krampus); a `decided_by` value for `natural_order` ideas (what
  decides when "heredity can be mastered" fails? defects, chance, the product's own will). See
  `proposals` in the facts files.
- **Hard to tell apart:** `unresolved` against `not_stated` in `success`; `exceptional` against
  `clandestine` for a secret but not illegal corporate programme (TCRI); `lineage` against
  `trait_variant` for the child of a clone line (Kira).
- **Not used:** `transmit` with a variant the story cares about (none of my works had one, though
  Kira's birth was forced into it); `gender`; `method` (no dossier showed how anyone does science).

## 4. What the coding misses or over-records

- **The tone of the ending** decides *The Escape* and partly TMNT, and no slot holds it. Also
  missing are a short "whose side the ending is on" fact and a flag for "the ending is a reunion
  with the maker".
- **Science as a means of resistance.** In *Orphan Black* the made beings' own scientist (Cosima)
  uses genetics against its makers. The tiers count her cure as one `+1` against a dozen `−1`s.
  The portrayal measures the institution, not "science used by the victims", and that pattern is
  common enough to be worth a computed role.
- **Accidental creation of heroes** (TMNT, many superhero works) points `0`. So works whose heroes
  owe their powers to genetics come out negative whenever any institution in them is villainous.
  The `analyst_reading` catches this, but the rule does not.
- **Over-recorded:** in action-heavy works the chase and fight acts (*The Escape* 6–9, TMNT 13–15)
  pass S1(c) and the minimum set and are judged, but they all point `0`. They cost time and tell
  nothing about genetics.

## 5. `central_conflict` first

It was easy to write and useful, because it fixed the frame before the codebook's templates did.
For *The Escape*, the coding later made me see that the twist (the buyer is the maker) is as
central as the driver's choice. My sentence does not mention it; I left it unchanged. For TMNT my
sentence is about acceptance, which the coding places in `identity_stance` and the idea; the
portrayal derivation never touches it.

## 6. Changes I would make, ranked

1. Settle reversal and rescue directions with one more worked reading. Is a genetic technology used
   to undo another genetic harm `+1` (rescuer) or `−1` (undoing)? Is a rescue from a programme
   `−1` or `0`?
2. Say which value of a changed judgement enters the tiers (§3.4 against §4).
3. Allow header-sourced dossiers' labels, or require inline tags in the dossiers.
4. Add an act or purpose for buying and selling beings, a purpose `eliminate`, and a motive for
   self-continuity.
5. Raise the S8 target for multi-season series, or code such series in season units by default.
6. Give the agentless creation of a protagonist some weight in the portrayal (or a computed flag),
   so that superhero-origin works are not decided only by their villains.

## 7. Time and effort

*Orphan Black* took most of the time: about half of the total, mainly in choosing which of the
many plot events are on the thread and assigning agents where the dossier is passive. Next came
choosing directions under the purpose question for escapes, rescues and reversals. The two short
works (*Limitless*, *Bigfoot vs Krampus*) took little time. Filling the sentinels was mechanical
once I used a helper with defaults.
