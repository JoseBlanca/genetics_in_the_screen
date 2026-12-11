# Feedback, agent B1 (stage 2)

Works: tt0040585 *Michurin / Life in Bloom* (1949), tt0083959 *Forbidden World* (1982), tt0388629
*One Piece* (1999 series), tt0629615 *SVU* "Birthright" (2004), tt1706680 *Seeds of Destruction*
(2011).

## 1. Work by work

- **Michurin.** The hard part was not the facts but what "genetics" means. The film is Lysenkoist
  propaganda: it endorses planned control of heredity (by crossing, mentor grafts and "new
  conditions") and condemns Mendelian genetics as reactionary. Every element points +1 as
  "advancing intervention", so the derived portrayal is positive. My own reading is `mixed`,
  because the science the film attacks is genetics itself. No technique fits grafting or
  environmental induction (proposal `induction`). Origin has no value for plants bred by crossing
  (`selected` is the closest). Using two societies for one country before and after the revolution
  was a judgement call.
- **Forbidden World.** The dossier is thin on agency: who reveals the human DNA, who feeds the
  creature the liver, and what becomes of Hauser and Glaser are all unknown. The creature's killing
  method, a DNA strain that "removes genetic differences", sets the key's step 2 (`modify`) against
  rule 3 ("a killing is always damage"). No technique fits it. No trait records the creature's
  transformation into an insect-like being.
- **One Piece.** This was by far the most work: two genetic arcs in a 1,180-episode series, a
  shared backstory (MADS), and a Wano event between them. The unit rule covers an arc plus
  stand-alone episodes, not two arcs, so I used two units by analogy. I coded 39 actions, against a
  target of about 15 for a serial; S8's protected categories (makers' acts on products, ends of
  stories, origin reveals) push the count up. The dossier is built from a fan wiki, so many
  characterisations are fan readings. Consent for prenatal modification by a father acting against
  the mother's refusal (`proxy` or `no_one`) is not decided by the parent-for-own-child exception.
  Sora's counter-drug sits between `modify` and non-genetic `care`.
- **SVU "Birthright".** A secret transfer of an existing embryo into another woman has no act: I
  coded `create` by analogy with donor overuse. Whether claiming a genetic child is `by_heredity`
  (rather than kinship "leverage") was not decided. With four `argue` actions on the central
  question and two tests, the count exceeded the target of 10 (16 actions). The identity question
  here is kinship, not personhood, and `identity_stance` fits it badly.
- **Seeds of Destruction.** One review-based dossier, with the villain unidentified and the
  resolution generic. Several slots are guesses: who defeats the plants, and the official's motive
  (the only motive given is a reviewer's label, "self-interested"). No purpose fits "absorb toxins"
  (proposal `remediate`). This work showed the mixed-threshold problem (section 6, item 3).

## 2. Unclear or conflicting rules

- **§2.3 key step 2 against rule 3 (2_facts.md):** a genetic killing (a DNA strain that dissolves
  victims) is both `modify` (first yes wins) and `damage` ("a killing is always damage").
- **§2.2, agent `not_stated`:** the documents do not say which slots (purpose, motive, success,
  beneficiary, defies) apply to an action whose agent is unnamed. "The reason for the deception is
  revealed" and "an audit shows" are common in synopses.
- **Units (1_foundations.md):** there is no rule for a series with two or more arcs and no
  stand-alone episodes. Nor is it clear whether a participant in two units is judged once or once
  per unit.
- **§2.4 `by_heredity`:** the line between an act "because of a genetic tie" (Michele abducting
  her genetic daughter) and "kinship used only as leverage" is clear only at its extremes. The
  judgement readings then set kinship acts to 0 anyway.
- **§2.7 consent, the parent exception:** a parent who modifies the unborn "for their benefit" is
  `proxy`. But Judge claims his sons' power as their good while acting for his dynasty and against
  the other parent's refusal.
- **§5 `regime`:** the "the intervention the story turns on" test is ambiguous when an ordinary
  technology (IVF) is abused in secret. Ordinary IVF gives `normalised`; the doctor's secret act
  gives `clandestine`.
- **§5 several societies:** it is unclear whether one country before and after a revolution counts
  as two contrasted societies.
- **3_judgements §4, mixed threshold:** with three non-zero elements, one minor element on the
  other side makes the work `mixed` (1 of 3 is exactly a third). This happened in *Seeds* when I
  tried direction +1 for the heroine's identification of the seeds. The derived value then depends
  on a borderline direction for a minor act.
- **3_judgements §4, the maker tier:** sympathy for a maker (Vegapunk) is never reached when the
  action tier decides. So "good scientist, bad uses of science" reads as negative.

## 3. Vocabularies

- **Missing terms:**
  - technique `induction` (heritable change claimed from grafting or conditions, as in Lysenko);
  - purpose `remediate` (cleaning the environment);
  - relation `colleague_of`;
  - an expression state for a dormant variant that awakens later (Sanji);
  - an `origin` value for bred crosses;
  - a `mind` value for a person whose will is erased (Kuma);
  - an `affiliation` value for a pirate or adventurer crew (I used `criminal`);
  - `knows_origin` has no `not_stated`.
- **Hard to tell apart:**
  - `modify` and `care` for a drug that undoes a genetic alteration;
  - `halt` and `damage` for a bombardment that destroys a scientist's work for non-genetic reasons;
  - `reject` and `free` for renouncing a claim on a child.
- **Never used in my works:** `transmit`, `prevent`, `substitute`, `raise`; the techniques
  `mutagenesis`, `swap` and `evolution`.

## 4. What the coding misses, and what seems useless

- **It cannot tell "genetics" (the science) from "genetic intervention".** A film attacking
  Mendelian genetics while celebrating planned heredity comes out positive. This matters for the
  Soviet and Lysenko-era corpus, and for any work that pits one theory of heredity against another.
- **Physical transformation of a made being** (the creature evolving) has no trait.
- **The scientist's own wish** (Vegapunk's peace) **against the use the sponsor makes of the work**
  is recorded only scattered: an `argue` for, `instigator`, `scientist_ethics: conflicted`. A slot
  for "work turned to ends its maker opposed" would capture a common plot.
- **Seemingly useless in these works:**
  - `access` (always `not_applicable`);
  - long relation lists for clone sources in One Piece, which add little;
  - `beneficiary` on agentless or not-stated acts.

## 5. central_conflict

It was easy to write for all five works, and the coding did not make me want to change any sentence.
For One Piece the sentence had to cover two arcs, and it became long; a per-unit sentence would be
cleaner. For *Michurin*, the coding confirmed that the conflict is between two theories of heredity.
That is exactly what the portrayal rule then flattens.

## 6. Changes I would make, ranked

1. A rule, or a value, for works that endorse one view of heredity and condemn genetics as a science
   (Lysenkoism, anti-Darwinist or anti-Mendelian works). Otherwise the derived portrayal is the
   opposite of what viewers would call the work's view of genetics.
2. Units for series with several arcs (one `central_conflict` and one minimum set per arc), and a
   rule for participants shared across units.
3. Raise the `mixed` threshold or require a minimum count (e.g. at least two elements on the smaller
   side). One borderline element should not flip a three-element work.
4. Resolve `modify` versus `damage` for genetic killings, and `modify` versus `care` for drugs that
   undo a modification.
5. Slot rules for agent `not_stated`, and `not_stated` for `knows_origin`.
6. An explicit act rule for wrongful embryo transfer: is it a create, a use or a substitute?
7. New terms: `induction`, `remediate`, `colleague_of`, and a dormant/expressed state for variants.

## 7. Time and effort

One Piece took about half of the total effort: segmentation, units, and judging 55 elements. The
fact coding took more effort than the judgements in every work. Most of it went to S1 decisions
about what is on the thread and to the doubts. The judgements were quick once the directions were
decided, but deciding directions for non-genetic acts by or against scientists (the bombardment,
the investigation of a doctor) needed the most thought.
