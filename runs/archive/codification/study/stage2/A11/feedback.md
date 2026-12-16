# Feedback, agent A11 (stage 2)

## 1. Per work: what was hard

- **The Creature Walks Among Us (tt0049103).** The transformation is surgical, but the characters
  call it "a basic mutation" and argue about whether it changes "the gene structure"; Morgan says
  "we only changed the skin". The act key (does the genome change?) defers to "the story's framing",
  and here the framing is itself contested inside the story. I coded `modify` with technique `none`,
  but `none` is meant for genetic acts done by no genetic method, not for a contested genome change.
  Whether the creature's return to the sea is an end (a death?) is not stated.
- **Island Claws (tt0080933).** The film leaves the cause open: lab "genetic tinkering" vs a nuclear
  spill. `agents: contested` works, but `regime` has no value for "maybe no human genetic
  intervention at all" (proposal below). The dossier rests on one review; fates are missing. Whether
  a suggested cause is enough to give the making a direction of +1 is unclear.
- **Twins (tt0096320).** The richest of my works for the codebook. Hard parts: whether Mary Ann is
  the egg source or a carrier; whether abandoning Vincent is `by_heredity` (it's inferred from
  "genetic failure"); and whether Julius seeking his twin is a kinship act or `by_heredity`. The
  three makers' acts split +1/−1/−1, so the result is exactly at the one-third threshold for
  `mixed`.
- **Virus (tt0117716).** The dossier stops mid-story ("sets off to confront Black"): no ending, no
  S9 actions. The opening lab accident happens in the first scene, while the creation is
  backstory; rule C9 puts the deaths on the `create`.
- **Mission: Impossible II (tt0120755).** S1(e) brings in every act that fights or exploits the
  virus, which gives 17 actions. Self-injection to keep a virus away from others has no clean act:
  it isn't `care`, `damage`, a test, or a release. One sentence (Ambrose steals the cure and kills
  the scientist) holds two acts on two patients.
- **Day of the Dead 2 (tt0411269).** The maker of the virus is unknown ("American make", "alien
  virus"), so the `create` has agent `not_stated`. Heredity motifs come from lectures heard in the
  background, and I coded them as an `argue` by an unnamed lecturer, which feels forced.
- **Extraordinary Measures (tt1244659).** Nothing fits the making of a drug: `create` is for beings
  and genetic products, so the research is `discover`. Founding a company and selling it have no
  act; I used `reject` (John ends his own job) and `use` (the project changes hands), both
  stretched. The worked reading gives non-genetic therapy direction 0, so a film wholly favourable
  to research derives as `neutral`. My reading is `positive`.
- **Inspector Gadget (tt4272464).** It was easy as a `mention`. The two-segment episode isn't a
  case of the units rule; I coded it as one work with only the second segment on the thread.
- **Happiness (tt14979052).** The dossier says explicitly that nothing genetic is described: the
  plague comes from a failed drug. I coded it as a pathogen work under S1(e), but the series meets
  none of S1(e)'s conditions ("made or natural, identified or traced genetically"). The contagion
  rule makes the virus the agent of the bite, so the antagonist's act ("bitten by the president")
  disappears from the coding. There is no ending.
- **Troll 2 (tt29232158).** The genetics is a mid-credits sting, so it is coded as `mention`. S11
  then leaves out the whole main plot: the secret government facility, the order to kill the troll,
  and the sanctuary. Yet that plot is what makes the sting read as a condemnation of secret science.

## 2. Unclear or contradictory rules

- **§2.3 key step 2 with a contested framing** (Creature): "the story's framing decides", but what
  if characters dispute the framing? There is also no technique for "a non-genetic method framed
  as genetic" (surgery called a mutation).
- **§2.2 contagion rule vs antagonists** (Happiness): "for a contagion the pathogen is the agent,
  not the infected host" removes the act of a named villain who bites someone. The rule should
  allow the host as agent when the story holds them responsible.
- **S1(e) scope** (Happiness): does a pathogen work with no genetic element at all qualify? If not,
  the work has an empty thread and the minimum set is empty.
- **S11 and the frame** (Troll 2): the minimum set for `mention` covers only the genetic thread, so
  the context that gives the genetic act its meaning is uncoded and the judgement rests on the
  dossier writer's framing.
- **Consent on a declined killing** (MI2, action 12): consent is coded on `damage` only with
  purpose `relieve`. A carrier who begs to be killed to stop an outbreak has purpose `contain`, so
  her request has no slot.
- **Abstract participants and `stance`**: `argue` with a knowledge topic (urging silence, warning
  someone they're unprepared) has stance `not_applicable`, so who is urged to do what is lost.
- **Expression on nonvolitional transmit** (Extraordinary Measures): "as the agent designed or
  predicted" has no meaning when nobody predicted. I followed the Bad Seed example (`as_predicted`).
- **`decided_by` for `natural_order` ideas** borne out `no`: none of the values fit (Creature, ID1).
- **The format's consent value**: the documents write `incapable/no_one`. I stored the leaf only
  (`no_one`), but the format never says which.
- **Participants directions (tier 3)**: is a geneticist who opposes the specific intervention
  (Morgan) a +1 practitioner or a −1 resister? The question "advances ... the people who practise
  them" points both ways.

## 3. Vocabularies

- **Missing:**
  - `regime` has no value for a story that leaves the genetic cause open (Island Claws; proposal
    made).
  - No act for making a non-genetic product (a drug, an enzyme), or for founding or selling a
    company or project.
  - No act for carrying a pathogen in one's own body to deny it to others (MI2 ×2).
  - No relation term for uncle/niece or aunt/nephew (Inspector Gadget).
  - No technique for "non-genetic method framed as genetic".
- **Never used by me:** `substitute`, `prevent`, `transmit` beyond one natural inheritance;
  techniques `swap` and `evolution`; purposes `spare_parts`, `food`, `labour`; motive `cruelty`.
- **Hard to tell apart:**
  - `use` vs `confine` for a captured creature kept for study.
  - `use` vs `damage` for blackmail (`damage` lists "coerces").
  - `reveal` vs `argue` when a speaker reveals and judges in one line ("genetic failure").
  - `halt` vs `damage` for destroying a pathogen or samples.

## 4. What the coding misses / records uselessly

- **Misses:**
  - Genre and register weight. A one-line "genetic-mutant serum" in a slapstick cartoon and a
    bioweapon thriller derive the same `negative`.
  - Whether the genetic element is a MacGuffin: MI2's virus is the stakes of a heist. A slot such as
    "the genetic element is the object of a chase / the cause / the theme" would help clustering.
  - The biomedical-research films (Extraordinary Measures) derive `neutral` while plainly celebrating
    research on a genetic disease. The portrayal of "science for genetic disease" isn't captured.
- **Seems useless here:**
  - Many relations (`works_under` for every henchman or teammate).
  - Portrayal traits for most characters: almost always `not_stated`.
  - `beneficiary` on acts with obvious beneficiaries.

## 5. central_conflict first

Writing it first was easy and fast. The coding made me want to change two. For **Happiness**, my
sentence frames an officer exploiting an immune woman, and the coding shows how little genetics is
there. For **Troll 2**, my sentence names the secret troll-growing as a third strand, and S11 then
codes only that strand: the sentence captures the film better than the coding does. I did not
change either.

## 6. Changes I would make, ranked

1. Decide the scope of S1(e) for pathogen works with no genetic element (exclude them, or code them
   with a flag), and let a responsible host be the agent of an infection.
2. Add acts, or explicit rulings, for making a non-genetic product (drug, cure) and for transferring
   a project or company. They recur in biomedical and pharma stories.
3. Give the analyst a way to weigh a work's register and the genetic element's centrality in the
   portrayal (or record both as context that the analysis uses), so MacGuffins and one-liners don't
   derive the same as theme films.
4. For `mention` works, allow the frame actions that give the genetic act its meaning (Troll 2's
   secret facility vs the sanctuary) into the minimum set.
5. Add a `regime` value for an undecided cause.
6. Clarify `modify` when the genome change is disputed within the story.
7. Allow consent on any `damage` the patient asked for, not only with purpose `relieve`.

## 7. Time and effort

The fact coding took most of the work: segmentation, choosing acts where none fit cleanly, and the
patient and outcome bookkeeping. Within the judgements, directions took the most thought, because
each needs one sentence of reason. The judgements themselves were quick once the facts were
coded. The thinnest dossiers (Island Claws, Virus, Happiness) were fast to code, but most of what
I wrote for them sits in `doubts`.
