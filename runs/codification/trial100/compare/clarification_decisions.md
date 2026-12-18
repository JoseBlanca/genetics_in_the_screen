# Curator decisions on the sheet-B clarifications (reviewed one by one, 2026-12-17)

Applied to sheet B only after the review is complete.

## 1. Who is a practitioner (clarifications list item 2)

Curator: a practitioner is somebody who implements, orders, or clearly defends or pushes for a genetic
intervention, scientist or lay person. No list of every case: a definition, a few examples, and the
coder's own judgement.

Wording for judgements.md §9 (and the format's D9):

> A **practitioner** is anyone, scientist or lay, person or institution, who carries out or orders a
> genetic intervention, or clearly defends or pushes for one. For example, a ministry that funds a lab's
> embryo work is one; so is a character who argues for a eugenic programme without carrying it out.
> Someone who only refuses a genetic treatment is not one, nor is someone who only talks about
> genetics or reveals a secret without pushing for an intervention. In other cases, judge and give
> your reason.

Cases from phase 1: Buck (*Molly*) no; Jane (*Painkiller Jane*) no; the health department (*The
Lottery*) yes; the weapon buyer (*The Accidental Spy*) yes.

## 2. The acts and the victims of a wrong (clarifications list item 3)

Curator: (a) the wrong is what people do (making, releasing, covering up); a virus's killing (or that of
any made thing with no will) is evidence of the harm, not a condemned act: "the virus has no agency". (b) Victims are
everyone the work shows harmed by the wrong: a wrongdoer killed by their own creation ("a victim of
his own making"), and also grieving relatives and people threatened, since they are harmed too.

Wording for conflicts.md §7 (rows `violator, victims` and `acts`):

> Acts of a wrong: what its wrongdoers do or leave undone (making a threat, releasing it, covering it
> up). What a made virus, or another made thing with no will of its own, then does is evidence of the
> harm, not an act of the wrong.
> Victims: everyone the work shows harmed by the wrong, including a wrongdoer killed or hurt by their own
> creation, relatives who grieve, and people put in fear or under threat.

## 3. How a wrong ends when the wrongdoers' fate is untold (clarifications list item 5)

Curator: stopped (weapon recovered, plan foiled, makers exposed) → `defeated`, even when the makers'
fate is untold. Makers who die in the catastrophe they caused were punished → `defeated`. `mixed` only
for fates the story shows that differ. A later wrong by the same person does not change this one's
ending; `redeemed` only for regret about this wrong. `prevails` only when the wrongdoer got what they
intended: a harm they did not intend, with nobody paying, is not `prevails`.

New value (curator): `unpunished`: the harm stands, nobody pays for it, and it is not what the
wrongdoers intended (*Molly*: the doctors' surgery harms her; they meant to help; nothing befalls
them). Needs the sheet, the format, the validator and any script reading MV `outcome`.

## 4. Whether a fate is deserved (clarifications list item 6)

Curator: judge the dramatic framing, not who delivers the end. (a) *The Lottery*: the President's
assassination by plotters the work also condemns is still presented as a deserved end for him; films
often punish criminals through the world they live in, as a dramatic tool. (b) *The Twilight Zone*
"8": the story presents the octopus's killing of the scientists as deserved.

Wording for judgements.md §7:

> Whether a fate is presented as deserved is read from how the work frames the ending, not from who
> brings it about. A wrongdoer killed by other wrongdoers, by the world they built, or by what they made,
> is usually shown as getting a deserved end. Likewise, when a creature turns on those who used it, the
> work usually presents their end as deserved.

Technical (no ruling needed): when the facts give no ending act but a coded act plainly ends the story
(a killing), use it and add a doubt.

## 5. When the making itself is condemned, "playing God" (clarifications list item 8)

Curator: set the bar lower than proposed: if somebody says the maker is playing God, record it.

Wording for conflicts.md §6.2 (NV / MV / MT row):

> + MV-received_order when anyone in the work says the making is playing God, or otherwise names it
> wrong in itself (hubris, against nature), even in a single line, or the framing says so. A disaster
> that follows from the making is, on its own, the welfare wrong, not this one.

Open point put to the curator: does the maker's own boast ("I am God", *Deep Blue Sea 2*) count?

## 6. Heredity against upbringing (clarifications list items 7 and 12)

Curator (2026-12-18):
- Heredity asserted and not contested counts, at face value, as the work's answer: heredity
  (*She Demons*, *The Visitor*). "These are works that pretend to entertain and cover many topics, not
  scientific papers with extended discussions." A claim stands unless another line contests it.
- A work can defeat heredity without saying by which force (*Dobie Gillis*: "heredity isn't all that
  foolproof", love wins). Nurture and will often cannot be told apart: record that nature is defeated,
  not by which force.
- *Mommy's Little Princess*: behaviour put down to early neglect, not ancestry → nurture.
- *Clone High*: undecided on the first summary; more context given.

Consequences to settle in the sheet: AC-H1 no longer needs two argued forces; a lone uncontested
claim makes an entry; a new answer "against nature, force unspecified".
- *Clone High* (the clones are nothing like their originals): clearly against nature → heredity
  defeated, force unspecified.
- Proposed and not objected to (taken as agreed, 2026-12-18): (1) a lone uncontested claim counts;
  (2) new answer "heredity defeated, force unclear"; (3) the `nature_nurture` tag stays for works where
  heredity wins or loses against something; the work's answer is recorded in every case.

## 5 (follow-up). The maker's own boast

Curator: "I am God" (*Deep Blue Sea 2*) counts as hubris, "but we have to always consider the
context. These are general rules, but agents should use their own judgement."

## General (2026-12-18)

Curator, repeated across items 1, 5 and 6: give coders a definition and a few examples, not a list of
every case; say the rules are guidance and the coder judges in context. Each sheet edit is to be
written that way.

## 7. Site tags (clarifications list items 9, 13, 17, 18)

- 7.1 `military` (item 9): agreed: the armed forces acting in the plot (an army programme, soldiers, a
  naval strike, a body that wants engineered soldiers for war); intelligence, police or civilian
  agencies, and plans only announced, do not count.
- 7.2 `pregnancy_babies` (item 13): no rule on backstory births: "it depends on the context, agents
  should use their own judgements". Animal pregnancies that drive the plot may count.
- 7.3 `escape` (item 18): the readings are right (made or changed people escaping, accidental leaks
  count; freeing an unknown buried creature does not), but too specific to be a rule: "We don't want to
  overfit or to end up creating one specific rule for almost any rule. The rule is to use context and
  judgement." No edit beyond the general principle.
- 7.4 `heredity` for clones (item 17): "Clones can be used for nature-nurture questions": when a work
  uses a clone's tie to its original to ask what makes a person (*Clone High*), it is heredity, not
  only cloning. Do not add sheet A's "a clone's link to its original → cloning only".

## Change of approach (2026-12-18)

After 7.3: most remaining clarifications are case rules of the kind the curator does not want. Drop
them; add the general principle to each sheet; apply the rulings above, the technical fixes, and only
the method questions the curator decides.

## 8. One wrong or several (method question MQ1)

Curator: one wrong per kind of harm, including harms only mentioned, not just those the work dwells on
in scenes of their own. (Centrality still separates a passing harm from a central one.) This lowers
the conflicts sheet's "a single line carries nothing" bar for violations, as in item 5.

## 9. Eugenics, and a new tag eugenic_enhancement (method question MQ2)

Curator: eugenics is a plan or a discussion at the societal level and implies discrimination against
a group. *Red Virgin*, *Neon City*, *The Lottery*: eugenics. *Dobie Gillis*: no, just in favour of
nature. New tag `eugenic_enhancement` for plans to improve future people by design (*The Twilight
Zone* "8").

- `eugenics`: a plan or discussion at the level of society to control who reproduces, by judging people
  or groups hereditarily better or worse: sterilisation, segregation, marriage bans, breeding
  programmes. One person's choice of a mate is not.
- `eugenic_enhancement` (new): a plan to improve future people by designing what they inherit:
  designer embryos, germline editing, the making of a new or better human kind. People changed in their
  own lifetime → `human_enhancement`; a couple choosing an embryo only to avoid a disease →
  `predictive_testing`.

To do: add to the tag list and the site; after the trial, one tags pass over the corpus's works tagged
`eugenics`, `human_enhancement` or `genetic_engineering`.

## 10. A vice for killing as a means (method question MQ10)

Curator: add `ruthlessness` to welfare's vices: harming someone as a means to one's own end, without
regard for the victim (*Mouse*: the organisation kills a family to keep its experiment going).

## Applied without a ruling (consequences of the rulings above or of earlier ones; technical)

- Clarification 1, 4 (format parts), 15, 16, part 3: field names and formats.
- MQ12: `dilemma` only when the one who decides is torn between both sides (a definition).
- MQ3: the judgements overrides are examples, not a closed list (judgement principle).
- MQ7: ordinary IVF and non-genetic science are off the genetic thread (phase-1 ruling 3).
- MQ15: a work with no genetic thread: no judgements, portrayal `not_applicable` (Kevin ruling).
- MQ16: AC `situation` recorded in sheet B conflicts; derive reads it.
- Clarifications 20, 21: carry the existing rulings into tags.md.
- 2026-12-18, during phase-2 conflicts: §6.1 'two goods in one act' aligned with K7 (ruling 8: one violation per kind of harm, mentioned ones included); analysts launched before saw the contradiction, adjudicators after see the fix.

## After the phase-2 conflicts (2026-12-18)

11. **Steps of a larger wrong.** One wrong per kind of harm stays, mentioned harms included, but a harm that only serves as a step toward another wrong by the same person belongs to that wrong (captivity kept only to experiment; a lie that only lures victims). A harm with its own aim (killing a witness to protect a secret; blackmail through a child's illness) is still its own entry. Applied to sheet B `conflicts.md` K7 and §6.1 "two goods in one act". Reason: long series reached 20–70 entries (median 4 per work), one villain's experiment split into 4–11 entries.

12. **Reach of the genetic story.** On the genetic thread: what happens because of a genetic act, done to make it, protect it, use it or stop it, or done by its products, even by ordinary means. The bombing that contains a made virus (*All of Us Are Dead*) counts ("the harm it causes is caused only because of the virus"); the murder and cover-up that protect a genetic secret (*Nemesis*) count; the killings by plague-changed people (*Omega Man*) count. Out: genetics only as setting or prize, or only the topic of a dispute. Replaces sheet B §3's "Not either: a response to a genetic act's consequences…" clause.

13. **Wrongdoers.** Whoever the work holds responsible for the harm: those who order, fund or direct it count, even off screen (Sterling in *Shangri-La*, TCRI, Manticore); not those it presents as not responsible: will taken away (Isaac, *Dark Angel*), real coercion while objecting (Joshua, *V*). A willing follower of orders counts. Added to sheet B §7 `violator`.

14. **Outcome across units.** A wrong's outcome is judged from the whole work, not only its unit; a fall elsewhere counts when it answers this wrong (Manticore burned, *Dark Angel*), not when it is for something unconnected. Added to sheet B §7 MV `outcome`.

15. **Mockery is contesting.** A claim the work ridicules, or voices only through a figure it ridicules, is not taken at face value (*The Very Idea*, *Picnic on the Grass*: heredity left `open`). Added to sheet B §0 of conflicts and judgements, and to the AC-H1 appendix.

16. **Granted at the cost.** A side is granted only if someone the work does not condemn accepts the cost at stake, not merely wants the same good. *Man of Steel*: Jor-El wants Krypton saved but not at humanity's expense, so Zod's plan is a violation with `claimed_good` the race's survival. Added to sheet B K5.

17. **Breeding for a better kind.** Breeding or designing future people to improve them → `eugenic_enhancement`; add `eugenics` only when the plan marks out a group as worse (excluded, sterilised, culled, ruled over). *The Very Idea* → enhancement only; *Zardoz* and "Space Seed" → both. Added to sheet B tags.md.

18. **Who runs a eugenic plan.** Any planner that governs a population's or a people's reproduction counts (state, cult, ruling family, aliens), carried out or only discussed; `eugenics` still needs a group marked out as worse (*Babylon 5*'s Narn telepath plan → `eugenic_enhancement`). Added to sheet B tags.md.

Applied without a ruling (2026-12-18): the AC-G2 appendix's reading of the poles assumed a copy never has the original's mind, so it read backwards for a clone given the original's memories (*Stargate Atlantis*'s Beckett). The poles now name the ground on which the work settles identity (body or mind), and the verdict follows from what the copy shares.

19. **Claimed good for revenge, money, power.** What the violator says or shows they serve, read generously but not invented. Revenge → `esteem` (a due collected); money for its own sake → `none` (`welfare` only when shown serving a need); power for its own sake → `none` (`security` only against a real threat); `not_stated` only when the motive is never shown. Added to sheet B §7 MV and conflicts_format.

Applied without a ruling (2026-12-18): centrality in units made of separate episodes (no single climax) — `central` if the entry launches the unit's arc, recurs across its episodes or settles it. Proposed by several adjudicators; added to sheet B §7 `centrality`.

20. **Method.** Two analysts plus an adjudicator worked well (curator); proposed as the standard for conflicts and judgements, with the two analysts on different models. The 80 works are revised to decisions 11–19 before the judgements; a team test (two independent teams on 10 works) measures whether adjudication raises agreement.

21. **Grave steps stay separate.** Decision 11 is limited: a step toward a larger wrong is folded in only when the work does not weigh its harm on its own. A killing, another grave harm, or a step with scenes of its own stays a separate entry with its own outcome (the parents murdered "to match the variables" in *Triptych*; the unpunished shooting in *Yasha*; Annie's murder in *Dark Angel*). Captivity kept only for the experiment, or a lie that only lures victims, is still folded in. Added to sheet B K7 and §6.1. The revisers' 61 merges are re-checked against it.

## After the phase-2 judgements (2026-12-18)

22. **Genetics used to undo a genetic change.** A genetic technique that cures or undoes a change,
    shown by the work as the rescue, points toward genetics (`1`), even when what it undoes was
    made by genetics (a gene therapy turning hybrids back into humans; separating two fused beings
    by their genetic code). Undoing points away (`-1`) only when the work frames it as renouncing
    the practice (a person choosing to give up an enhancement). Sheet B judgements §9 D5 and the
    directions appendix.
23. **Which elements to judge.** Judge the minimum set, the elements the conflict entries carry,
    the agents of the genetic acts they cite, and any other element only when the work clearly
    endorses or condemns it. Elements the work takes no stance on are left out, not listed as
    `unmarked`. Sheet B judgements §2 J6 and §6.
24. **Who is doing genetics (practitioner).** One definition for the direction and the scientist
    record: whoever carries out, orders or pays for a genetic intervention (making, altering,
    selecting, breeding or cloning a living being, or testing genes to classify, diagnose or treat),
    or clearly argues for one. Applying a product of genetics to a living being counts (a gene
    therapy, a serum, releasing an engineered virus on people). Not: those who only use a made being
    otherwise (ride, keep, fight beside it), freers, hunters, destroyers or stoppers of a product or
    programme; a made being using its given powers; parents of a natural conception; tests used only
    to identify (forensic, paternity). Scientists and clinicians keep a record either way. Sheet B
    judgements §9 and §10.
    The derivation (derive_B.py) takes as practitioners the agents of a unit's genetic acts whom the
    analyst gave a scientists record that is not `not_applicable`.

25. **Very long series split by storyline.** A series with more than about 30 episode dossiers is coded
    by storyline groups, so that every episode dossier is read: one facts coder per group and a joiner;
    two analysts and an adjudicator per group for conflicts and judgements; a joiner writes the
    series' portrayal and intervention outcome. Applied to Heroes (`trial100/heroes_split/`); Dark
    Angel and Stargate Atlantis stay as coded.
26. **Genetics as only the background.** A made or altered cause in the background puts what follows
    from it on the genetic thread (an engineered virus behind a zombie world). A natural inborn kind
    (people born with powers) counts only where the story ties the act to the kind's genetics at that
    point: a gene test or DNA record, breeding, a cure, an experiment or a programme to change the
    kind, an argument about heredity the story takes up; a label given elsewhere in the work is not
    enough. A storyline with nothing on the thread is setting only: not a unit, no conflicts, no
    portrayal; the series is judged on its other storylines. Facts sheet §2 (new row) and S1 (b);
    sheet B conflicts §3 (genetic thread).

## Batch after the freeze (curator, 2026-12-18; `pending_problems.md`)

27. **The work's main genetic act stays judged** (items 4 and 13). Amends decision 23: a work's
    or unit's main genetic act is always judged, as `unmarked` when the work takes no stance on it
    (it then weighs on neither side). An element outside the minimum set that the work both
    endorses and condemns (`contested`) is kept: it is a stance. Only extra elements with no stance
    are left out. Sheet B judgements §2 J6 and §6; applied in the batch revision.
    Triage: the one-work practitioner and storyline questions (items 1, 2, 3, 5, 7, 8, 9, 10) stay
    as the coders and revisers decided; item 6 is settled by the derivation fix (T1).
28. **Going back to the natural way is not a cure** (item 14). The exception in direction key D5
    ("a genetic cure the work shows as the rescue keeps the practice going: 1") covers only curing a
    living being. An act that returns reproduction or a population to its natural course and ends
    the regime's practice (*Sexmission*: male gametes put back into the incubators) ends the practice:
    `-1`. Sheet B judgements D5; applied in the batch revision.
29. **IVF alone is not a genetic act** (item 15). Ordinary IVF (fertilising eggs to make embryos,
    with no selection, testing or change of genes) is not a genetic act, and those who do, order or
    seize it are not practitioners by it (as in the scope rule and phase-1 ruling 3). Where a made
    cause is in the background (*The Lottery*: a virus made as a weapon that sterilises people),
    the work stays on the genetic thread by decision 26, and the fight over the IVF embryos is a
    response to that cause's consequences: direction `0`. Facts sheet (technique
    `assisted_reproduction` alone is no genetic creation) and sheet B judgements D5; applied in the
    batch revision.
30. **Tags by judgement, rules as a guideline** (item 16). The tags are set by the taggers' own
    judgement, from the dossier and the facts; the tag rules (`derive_tags.py`) are a guideline,
    not the value. Where rule and tagger differ, an adjudicator reads the work and decides, with
    the rule's basis in view but on their own judgement. The rules are kept and not tuned further.
    Trial100: the 215 differences in `derived/tags_calibration.md` go to tag adjudicators.
31. **Ordinary medicine is not genetics** (ten-work check: *The Omega Man*, *Save Sandra*). A medical
    treatment (vaccine, serum, transfusion, stem cells, a drug) counts as a genetic act only when the
    story makes it genetic: it was made by genetic engineering, it changes or repairs genes, or the
    story presents it as genetic; or it is current genetics that is part of ordinary medicine (a
    genetic test or diagnosis in the clinic, embryo screening) and the work shows it as such.
    Otherwise it is ordinary medicine: whoever gives it is not a practitioner by it, and it points
    neither way. Amends decision 24 ("applying a product of genetics"). Facts §2 `technique`
    (`biologic`), sheet B judgements §9; the 27 works with a medical act coded genetic are rechecked
    in the next batch.
32. **Nature versus nurture is not rated positive or negative** (review of the positive works:
    *Hamara Khandaan*, *Wounded*). A work in scope only as nature versus nurture (with or without
    forensics) gets no portrayal of genetics; its stance (nature, nurture, both) is the entry's
    scope. A natural inheritance (a gene passed down, not made or tested as science) is nature versus
    nurture. A story about who counts as family (a swapped baby, biological against social parents)
    is not nature versus nurture unless it asks what makes the person. *Hamara Khandaan* is out of
    scope (sex determination by chromosomes only). *Riverdale* is also filed under genetics (plot theme):
    it shows predictive genetic testing as a practice. Applied in `derive_all.py` (`rating_status`).
