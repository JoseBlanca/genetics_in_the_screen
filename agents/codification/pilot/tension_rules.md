# Computed tensions: the rules (pilot, written 2026-12-10, before any pilot coding)

The rules that find elemental tensions in a fact coding and its judgement analysis
(`4_analysis.md` §3.1). The script `compute_tensions.py` is authoritative; this is its summary.
**The rules are frozen** at the commit that precedes the launch of the pilot. They are first
compared, unchanged, with the tension analysts; any revision comes after that comparison
is recorded, and is then tested on the validation set (`1_foundations.md`).

Smoke test (not tuning): the script runs on the 41 codings of `prototype_test/` (older format),
with no rule errors, finding 8 tensions per coding on average. That is probably too liberal;
the pilot will tell.

## How every rule works

- Each rule collects elements (actions or participants) that **carry** the first or the second
  pole, in the order the tension sheet gives them, and notes how a pole's good is **at stake**
  (harmed, argued for, defied) without being carried.
- **Present** when at least one pole is carried and both poles are carried or at stake.
  Otherwise, if anything was found, the tension is listed as `brushed_absent` with the reason.
- **Bearers** are the agents of a pole's actions (or the participant itself).
- **Mode:** `dilemma` if a participant bears both poles, or a bearer has `attitude_to_own_work`
  doubting or regretful (or a change in it); `opposition` if both poles have bearers and none is
  shared; `implicit` otherwise.
- **Answer:** each judged pole element supports its pole if `endorsed`, the other pole if
  `condemned`; `contested` makes it `open`. Support on both sides gives `compromise`; on one, that
  `pole`; none, `undetermined`. `tragic` if bearers of both poles suffer a `life` harm. Classes 4.2,
  5 and 6 have their own answers (below).
- Motives are read by leaf, never by branch. Self motives: wealth, power, ambition, pleasure,
  self_preservation. Motives for others: compassion, obligation.

## The rules

| Tension | First pole (carried / at stake) | Second pole (carried / at stake) |
|---|---|---|
| 1.1 Knowledge and power | an idea `natural_order` asserting; an `argue` for it / a genetic act that `defies` a warning or ban; harm to others caused, directly or not, by a genetic act | intentional genetic acts with purpose know, mastery, heal, enhance, or `create`/`modify` |
| 1.2 Mortality | the attempt declined or stopped / harms that follow from it; a copy standing for the dead (`continues`) | acts with purpose replicate, genetic acts with purpose mastery or motive self_preservation; `continues` |
| 1.2.1 Ending one's own suffering | `argue` against it by others / the person's own life | an act with purpose relieve whose agent is its patient or beneficiary |
| 1.3 Designed against given order | an organisation acting on a population with purpose control or shape_heredity / several regimes | acts against the designers (free, damage, reject, halt, argue); evading with `defies: ban` |
| 1.4 Perfection against acceptance | prevent, selection or a hereditary `rule` with purpose heal, enhance or shape_heredity | such acts declined; `accept` or `care` of carriers by heredity / carriers harmed |
| 1.5 Purity against mixture | the hybrid destroyed, rejected, confined or prevented; ideas of purity | a hybrid or mixed-kind being |
| 2.1 Own life against duty | intentional acts with self motives or `love` that harm others (or `by_omission`) / — | acts with compassion or obligation for others / others harmed |
| 2.1.1 Using another | use, damage or confine of a non-consenting patient, harm intended or foreseen, for the agent's own side; help declined with self motives | — / the one used |
| 2.2 Authority against rebellion | obedience (motive orders) / the authority or rule defied | a subordinate or product acting against its superior or maker; `defies: ban` (obedience alone does not stage it) |
| 2.2.1 Lay against expert | experts' `argue` against or `reject` of lay agents / warnings or bans defied by lay agents | genetic or healing acts by lay agents |
| 2.3 Relation against freedom | care, accept, raise within a relation / the relation refused, or used or harmed | reject or free between related participants, or purpose evade; use or damage of a relation (obligations met with nothing against them do not stage it) |
| 2.3.1 One against many | a rescue at a risk to the rescuers / the one's good | self-sacrifice for others; a single patient harmed, intended or foreseen, for a group that is not the agent's own side; an organisation overriding consent (public health); a member left behind (help declined) |
| 2.4 Maker and made | the maker's care, raise, accept of its product / what is owed to it | the maker's use, confine, reject, damage, halt, prevent of it; the product's free, damage, reject, halt against its maker (a maker who only cares: absent) |
| 2.5 Right to know against protection | a genetic truth revealed or discovered / a secret genetic or kin relation | a genetic truth concealed; a test declined / the truth harming (mind, bonds) |
| 2.6 Merit against endowment | the excluded substituting or defying a ban; an idea decided by will / unequal access | rule or reject by heredity |
| 2.7 Punishment against forgiveness | regretful attitude; self-punishment; punishing one who harmed the agent | `accept` of one who harmed the agent / forgiveness |
| 3 Social order against freedom | an organisation controlling a population / several regimes | evading the organisation |
| 4.1 Growth | — / the protagonist's safety | the protagonist risking itself for its own ends (intended or foreseen self-harm) |
| 4.2 Humans against nature | a nonvolitional, instinctive or agentless act harming a population or group | intentional acts against the threat. Answer from `practice_at_end` of the threat: abolished → overcome; contained or continues_covert → survived_at_cost; continues_open → lost. The threat's `origin` is noted |
| 5.1 Destiny against freedom | an asserting idea (mind, body, health, group) tested, with `decided_by: will` or a hereditary discover, rule or reject in the work | `decided_by: will`; `expression: contrary`. Answer from `borne_out`: yes → first, no → second, mixed → compromise, open → open |
| 5.2 Nature against nurture | an asserting idea (mind, body, group) tested, with `decided_by` upbringing or circumstances, or a hereditary raise or substitute | hereditary raise or substitute. Answer from `borne_out` as in 5.1 |
| 5.3 Original against copy | `shares_genome_with` involving a clone / uniqueness | `continues`. Answer from an `identity` idea: borne out yes → second |
| 5.4 Belonging | the child of the blood (genetic and rearing parents differ) / the group of birth | the child of the bond; `member_of` begun or ended; `substitute` |
| 5.5 Assigned against chosen role | a product made for labour, reproduction, weapon, spare parts or spectacle / `social_axis: sex_gender` | the product freeing itself, rejecting or defying; with sex_gender, any act that defies |
| 6 Us against them | care or accept across the boundary; inclusion (`member_of` begins) | damage, confine, reject, or a hereditary rule, on the other. The boundary: `social_axis` not none, or hereditary acts on a group. Answer: the endorsed treatment (attacked, included, as a brother; attacks condemned → as a brother) |
