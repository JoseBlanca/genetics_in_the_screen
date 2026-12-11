# Feedback, agent B1 (stage 1b)

Works: tt0008273 *Married in Name Only* (1917), tt0059914 *The Wild, Wild Planet* (1965), tt0394905
*Star Trek* "Miri" (1966), tt0071508 *Flesh for Frankenstein* (1973), tt0562850 *Doctor Who*
"Genesis of the Daleks" (1975).

## 1. Per work

- **Married in Name Only.** There is no genetic technology, only a family-history "report" and a
  couple who abstain. Several things had no fitting value: the abstention (`prevent` with technique
  `selection` was the closest), the never-conceived children (no patient role fits; their consent
  has no meaning), and how Robert "learns" he was adopted (`discover` or `reveal`?). The whole
  portrayal rests on one judgement: whether the 1917 film presents the abstention as the right
  choice (then positive) or only as a cost (then contested, so neutral). The dossier cannot decide
  it. Whether insanity is `claim` health or mind alone decides `heredity_stance`.
- **The Wild, Wild Planet.** The dossier itself says the film does not explain how the abductions,
  the shrinking and the body-graft relate to the "perfect race". S1 does not decide which of the
  villain's crimes are on the thread. The villain's eugenic act is a plan that is never carried
  out (the graft), so I coded the act he does carry out (taking Gomez) and gave it a product that
  never exists. No fate is given for the antagonist.
- **Miri.** The dossier does not know whether the life-extension experiment was genetic. The
  portrayal of the episode depends entirely on coding it as `modify`; if it is not genetic,
  everything is direction 0 and the result is neutral. The plague is an unintended product of a
  `modify`, and the act tree has no place for that. Many of the plot actions (the theft, the
  beating, the kidnapping) are only loosely on the thread.
- **Flesh for Frankenstein.** The dossier says explicitly that there is "no genetic intervention",
  only surgery and reanimation. Because `create` is genetic by definition, a reanimation film is
  coded and judged as a genetics film, and it comes out negative on science. Two sex acts kill a
  partner, and there the rule that a killing is always `damage` collides with the rule that sex is
  `accept` or `use` with consent coded. The head transplant fits neither `modify` nor `care`.
- **Genesis of the Daleks.** Easy to segment but long (a six-part serial). It was hard to give
  directions to murders done to keep a project going, and to judge the Doctor's hesitation (I chose
  `contested`). An accidental `prevent` by the product itself had no clear agency or purpose.

## 2. Rules that were unclear, contradictory or needed interpretation

1. **A killing in a sex act** (`2_facts.md` §2.3, step 3 against the paragraph on sex): which act
   is it, and is consent coded? (*Flesh for Frankenstein*, actions 7 and 9.)
2. **`create` is genetic by definition** (§2.4). Assembled or reanimated beings with no genetic
   framing enter the thread and the portrayal. This needs either a non-genetic `create` (or a
   technique such as `assembly` that makes the act non-genetic) or a scope rule.
3. **Plans never carried out** (§2.3) against **eugenic aims that drive the plot** (*Wild, Wild
   Planet*): the genetic content of the work is a plan, so a strict reading codes almost nothing
   genetic.
4. **S1 (c), one step.** The obstruction of an investigator (two steps from the genetic act) and
   the actions that resolve the plot (the children's return of the communicators) fall just
   outside the thread. I coded some of them and said so; another coder may not, so the coders will
   disagree on segmentation.
5. **`argue` about a practice** (§4). The direction rule is written for ideas. When a character
   urges the halt of a programme (the topic is a practice), I applied the idea rule by analogy.
6. **Direction of acts that preserve a project** (murder of a critic, sabotage) (§4): I gave them
   +1 as "advancing" the project. The rule should say so explicitly, or give them 0.
7. **`learns`** (§2.3, key 4): the dossiers often say only that someone "learns" something. Whether
   that is `discover` or `reveal` is not stated, and the agent is then `not_stated`.
8. **Foresight has no `not_stated`** (§2.8), so I coded `unforeseen` where the dossier is silent.
9. **`practice_at_end`** must be a non-empty list, but a work with no genetic practice, product or
   pathogen (*Married in Name Only*) has nothing to list. I listed the idea as `not_addressed`.
10. **Identity of a transplanted head.** Is the creature Sacha? `continues` and `genetic_source_of`
    both fit badly.

## 3. Vocabularies

- **Missing terms:**
  - motive `reputation` (avoiding shame; *Married in Name Only*);
  - motive `jealousy` (Miri);
  - purpose `reward` (the creature given to Katrin);
  - technique `assembly` or `grafting` (*Flesh for Frankenstein*, *Wild, Wild Planet*);
  - a patient role for a being that is prevented from existing;
  - an origin or act for a pathogen that arises unintentionally from a `modify` (Miri);
  - a pathogen "carrier" distinct from the gestational `carrier` role (Spock);
  - a `contested` value for purpose (the children's intent in *Flesh for Frankenstein*).
- **Never used in my five works:** `transmit`, `substitute`, `rule`, `raise`, `expression`
  `contrary` outside one case; most `consent` proxy values.
- **Hard to tell apart:**
  - `free` and `care` for a "rescue" (captivity or danger?);
  - `use` and `confine` for a capture;
  - `prevent` and `damage` for destroying incubating products;
  - `authority` and `operative` for military officers.

## 4. What the coding misses, and what seems useless

- **Missing:**
  - Whether a work is about genetics at all. Reanimation (*Flesh for Frankenstein*) and an
    unexplained "life-extension experiment" (Miri) get a full genetic portrayal from a
    definitional rule. A slot for "how the work frames the intervention" (genetic named,
    biological unspecified, surgical, supernatural) would let the analysis drop or weight these.
  - The work's view of a social eugenic practice with no technology (abstaining from marriage or
    children). It has no direction in §4 unless it is read as "selection", and the portrayal then
    hangs on one judgement.
  - Satire. The register is coded, but judgements in a satire (*Flesh for Frankenstein*) are
    unreliable because the work mocks every side.
- **Seems useless here:**
  - the five portrayal traits: almost always `not_stated`, and the labels the dossiers give are
    stereotypes ("mad scientist") that the rules forbid;
  - `life_outside_work` for minor scientists;
  - the `UN` "the peoples of the universe" population, created only as a beneficiary.

## 5. `central_conflict` first

It was easy and quick: one reading, one sentence. The coding did not make me want to change any of
them. For *Genesis of the Daleks* the coding confirmed that the Doctor's dilemma is central. For
*Married in Name Only* the coding showed that my sentence names social shame as one pole, which the
fact slots cannot record (no motive for it). That is a sign of a missing term, not of a wrong
sentence.

## 6. Changes I would make, ranked

1. A genetic-framing slot or rule, so that works whose "genetic" act is surgical, supernatural or
   unexplained do not get a genetics portrayal by definition (§2.4 `create`, §4).
2. A rule for killings during sex (act, and whether consent is coded).
3. A rule for eugenic aims that are never carried out but drive the plot: code the attempt with
   success `stopped`, or code the plan.
4. Directions for `argue` about practices, and for acts that preserve or protect a genetic
   project.
5. Add the missing terms of §3, especially technique `assembly` and motive `reputation`.
6. Allow foresight `not_stated`, and a `contested` purpose.
7. Make S1 (c) say whether the actions that resolve a pathogen or genetic plot (obstruction,
   return of the means to cure) are on the thread when they are two steps away.

## 7. Time and effort

The segmentation took the most work: deciding what is on the thread (S1) and merging to stay near
the S8 target. Next came the act choice in the grotesque or vague cases (*Flesh for Frankenstein*,
*Wild, Wild Planet*). The judgement analysis was quick, because most acts are clearly endorsed or
condemned, but the portrayal of two works (*Married in Name Only*, Miri) hangs on a single fact or
judgement decision. Writing `doubts` is slow but useful.
