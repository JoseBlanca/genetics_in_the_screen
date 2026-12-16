# Computed tensions: the rules (written 2026-12-10, revised 2026-12-11 after the pilot)

The rules that find elemental tensions in a fact coding and its judgement analysis
(`4_analysis.md` §3.1). The script `compute_tensions.py` is authoritative; this is its summary.

**History.** Written before the pilot and frozen at commit c215afe. The pilot compared them,
unchanged, with the two tension analysts (`results.md`): reliable across coders (presence α
0.80) but too liberal (about 9 tensions per coding against 5; precision about 0.4, recall about
0.7), with the mode mostly `implicit` where the analysts said `opposition`. The frozen output is
kept in `computed/`.

**Status since the revision** (curator, 2026-12-11): the analysts' direct reading is the
measurement of tensions; these rules are a **check** that ties the analysts' tensions to coded facts
and flags tensions they may have missed (`4_analysis.md` §3). On the pilot codings, in sample, the
revised rules find 7.0 listed tensions per coding with precision 0.52 and recall 0.65 against the
union of the analysts (the frozen rules: 8.8, 0.44, 0.68); their output is in `computed_revised/`.
They are now to be tested, unchanged, on the validation set.

## How every rule works

- Each rule collects elements (actions or participants) that **carry** the first or the second
  pole, in the order the tension sheet gives them, and notes how a pole's good is **at stake**
  (harmed, argued for, defied) without being carried.
- **Present** when at least one pole is carried and both poles are carried or at stake.
  Otherwise, if anything was found, the tension is listed as `brushed_absent` with the reason.
- **Bearers** are the agents of a pole's actions (or the participant itself).
- **Mode:** `dilemma` if a participant bears both poles, or a bearer has `attitude_to_own_work`
  doubting or regretful (or a change in it); `opposition` if both poles have bearers and none is
  shared, **or** if a character harmed by the carried pole (a person) resists, flees, fights back or
  argues (an intentional `free`, `damage`, `reject`, `halt`, `argue`, `reveal` or `conceal` on a
  bearer, or any act with purpose `evade`, or any `argue`); `implicit` otherwise.
- **Answer:** each judged pole element supports its pole if `endorsed`, the other pole if
  `condemned`; `contested` makes it `open`. Support on both sides gives `compromise`; on one, that
  `pole`. With no judged support, the fates decide: if the bearers of one pole die and those of the
  other do not, the work sides with the survivors' pole; else `open` (there is no `undetermined`).
  `tragic` if bearers of both poles suffer a `life` harm. Classes 4, 5 and 6 have their own answers
  (below).
- **Sentinels:** a list slot holding only `none`, `not_stated` or `not_applicable` (such as
  `defies: ["none"]`) is empty. (The frozen rules read `defies: ["none"]` as a defiance: a bug that
  made 5.5 fire on almost any action.)
- Motives are read by leaf, never by branch. Self motives: wealth, power, ambition, pleasure,
  self_preservation. Motives for others: compassion, obligation.

## The rules

| Tension | First pole (carried / at stake) | Second pole (carried / at stake) |
|---|---|---|
| 1.1 Knowledge and power | an idea `natural_order` asserting; an `argue` for it / a `create` or `modify`, or an act for mastery or enhancement, that `defies` a warning or ban (not one done to heal: that is 7.2); harm to others in the act itself, or done later by what it made or released | intentional genetic acts with purpose know, mastery, heal, enhance, or `create`/`modify` |
| 1.2 Mortality | the attempt declined or stopped / harms that follow from it; a copy standing for a participant who died (`continues`; a copy of a living person is 5.3) | acts with purpose replicate, genetic acts with purpose mastery or motive self_preservation; `continues` for the dead |
| 1.2.1 Ending one's own suffering | `argue` against it by others / the person's own life | an act with purpose relieve whose agent is its patient or beneficiary |
| 1.3 Designed against given order | an organisation acting on a population with purpose control or shape_heredity / several regimes | acts against the designers (free, damage, reject, halt, argue); evading with `defies: ban` |
| 1.4 Perfection against acceptance | prevent, selection or a hereditary `rule` with purpose heal, enhance or shape_heredity | such acts declined; `accept` or `care` of carriers by heredity / carriers harmed |
| 1.5 Purity against mixture | the hybrid destroyed, rejected, confined or prevented; ideas of purity | a hybrid or mixed-kind being |
| 2.1 Own life against duty | intentional acts with self motives or `love` that harm others (or `by_omission`), not counting harm to one's own attacker (self-defence) / — | acts with compassion or obligation for others / others harmed |
| 2.1.1 Using another | use, damage or confine of a non-consenting patient, harm intended or foreseen, for the agent's own side; help declined with self motives | — / the one used |
| 2.2 Authority against rebellion | obedience (motive orders), by a participant that is not a product of its superior / the authority or rule defied, when someone rebels | a subordinate acting against a superior that is not its maker (a creature against its maker is 2.4) / obeying that harms others, foreseen or intended (conscience at stake). A ban defied is at stake only alongside a rebel act |
| 2.3 Relation against freedom or another duty | care, accept, raise within a kin or partner relation / the relation refused, or used or harmed; the taboo of a kin relation | reject or free between kin or partners, or purpose evade; use or damage of a relation; **forbidden kinship**: an `accept` with consent coded (sex) between parent and child or siblings, genetic or rearing, or with a copy of one's parent (`continues`, `shares_genome_with`). Employers, organisations, and maker and product (2.4) are excluded; obligations met with nothing against them do not stage it |
| 2.3.1 One against many | a rescue at a risk to the rescuers / the one's good | self-sacrifice: a `life` risk to oneself, intended or foreseen, for a group or population; a single patient harmed, intended or foreseen, for a group that is not the agent's own side; an organisation overriding consent (public health); a member left behind (help declined) |
| 2.4 Maker and made | **the creature is owed**: the maker's care, raise, accept of its product; the product's `free`, `damage`, `reject`, `halt`, `argue` against its maker (its freedom) / what is owed to it | **the creature is owned**: the maker's use, confine, reject, damage, halt, prevent of it; the product obeying its maker (motive orders) / the maker's claim (a maker who only cares: absent) |
| 2.5 Right to know against protection | a genetic truth revealed or discovered / a secret genetic or kin relation | a genetic truth concealed **to protect** (purpose protect, motive love or compassion, or a keeper's own kin secret not kept for wealth, power or ambition: privacy); a test declined / the truth harming (mind, bonds). A cover-up for gain does not count; truths told with no protection at stake do not stage it |
| 2.6 Merit against endowment | the excluded substituting or defying a ban; an idea decided by will / unequal access | rule or reject by heredity with a `wealth` or `standing` harm (jobs, rights, status) |
| 2.7 Punishment against forgiveness | regretful attitude; self-punishment; punishing one who harmed the agent (only alongside guilt or forgiveness: revenge alone does not stage it) | `accept` of one who harmed the agent / forgiveness |
| 2.8 Integrity against belonging (new) | a member that exposes, argues against, frees, halts or damages its own group (`member_of`, `works_under`) / being oneself, when someone changes or hides itself | a member that obeys its group to harm others while `doubting` or `regretful`; a being that modifies, hides or disguises itself to be accepted (purpose evade or bond, or self_preservation) / its place in the group; rejected by its own group |
| 3 Social order against freedom | an organisation controlling a population / several regimes | evading the organisation |
| 4.1 Growth | — / the protagonist's safety; the protagonist's `conceal`, `reject` or act to evade | the protagonist risking itself for its own ends (intended or foreseen self-harm); the protagonist who first hid, refused or fled, then `reveal`, `accept` or `care` towards the same patients. Answer from that act's `success`: achieved → overcome; partly → survived_at_cost; else lost |
| 4.2 Humans against nature | a nonvolitional, instinctive or agentless act harming a population or group | intentional acts against the threat. Answer from `practice_at_end` of the threat: abolished → overcome; contained or continues_covert → survived_at_cost; continues_open → lost. The threat's `origin` is noted |
| 5.1 Destiny against freedom | an asserting idea (mind, body, health, group) tested, with `decided_by: will`, or with someone classified by heredity who passes, hides or defies the ban (someone tries to be otherwise) | `decided_by: will`; `expression: contrary` (only alongside the above). Answer from `borne_out`: yes → first, no → second, mixed → compromise, open → open |
| 5.2 Nature against nurture | an asserting idea (mind, body, group) tested, with `decided_by` upbringing or circumstances, or a hereditary raise or substitute | hereditary raise or substitute. Answer from `borne_out` as in 5.1 |
| 5.3 Original against copy | `shares_genome_with` involving a clone / uniqueness | `continues`. Answer from an `identity` idea: borne out yes → second |
| 5.4 Belonging | the child of the blood, when both the genetic and the rearing parents act on the child / the group of birth | the child of the bond (idem); `member_of` begun or ended by a being whose genetic status or origin marks it; `substitute` by heredity |
| 5.5 Assigned against chosen role | a product made for labour, reproduction, weapon, spare parts or spectacle, **when its role is argued** (an `argue` by or about it) / `social_axis: sex_gender` | the product freeing itself, rejecting or defying, when its role is argued (otherwise 2.4); with sex_gender, any act that defies |
| 5.6 What makes a person (new) | use, confine, rule on a made being with a person's mind (or `contested` kind or origin); its reject, damage by heredity / the made being with a person's mind | accept, care, free of it; its own `argue` / ideas of claim identity |
| 6 Us against them | care or accept across the boundary; inclusion (`member_of` begins) | damage, confine, reject, or a hereditary rule, on the other. The other: a group or population the story marks (`by_heredity` acts on it, or `social_axis` not none), not one person harmed for its genes. Answer: the endorsed treatment (attacked, included, as a brother; attacks condemned → as a brother); `open` when no treatment is judged |
| 7.1 Rigour against intuition (new) | a scientist with `method: rigorous` / a rival (`rival_of`) of the other method | a scientist with `method: intuitive` / idem |
| 7.2 Caution against urgency (formerly 2.2.1) | an `argue` against, or a `reject` or `rule` on, those who persist / caution defied | an act to heal or to know that `defies` a warning or ban, by anyone, lay or expert |
| 7.3 Detachment against care (new) | a scientist's `use` of a subject with a mind (or unborn) to know | a later `care`, `accept`, `free` or `halt` for that subject / the subject harmed |
