# Sheet B: editorial clarifications and method questions after phase 1

Draft for the curator's review (2026-12-17). No sheet has been edited.

**Sources.** Every `feedback.md` under `runs/codification/trial100/{conflicts,judgements,tags}/{A,B}/`
(conflicts: 16 analysts and 8 adjudicators per sheet; judgements: 16 analysts per sheet; tags: 12 coders
per sheet), the tags comparison's disagreeing cells (`compare/tags_p1/comparison.md`), and `docs/rulings.md`
from "The 100-work trial: phase-1 facts" on. Feedback on sheet A counts where sheet B has the same gap.

**Triage.** An item is kept when (a) at least two agents raised it, or it came up in at least two works,
and (b) it changes a coded value (a code, a presence, a field, a carried or judged value, a direction, a
tag). The items dropped are listed at the end.

**Works** (phase 1, 20): *She Demons* (1958), *Dobie Gillis* "The Fast White Mouse" (1961), *The Night
They Took Miss Beautiful* (1977), *The Visitor* (1979), *Virus* (1980), *Neon City* (1991), *Molly*
(1999), *The Accidental Spy* (2001), *Degrassi* "Fight for Your Right" (2003), *Superman: Doomsday*
(2007), *We Need to Talk About Kevin* (2011), *Another World* (2014), *Deep Blue Sea 2* (2018), *Mommy's
Little Princess* (2019), *The Twilight Zone* "8" (2020), *The Red Virgin* (2024), *Clone High* (2002),
*Painkiller Jane* (2007), *The Lottery* (2014), *Mouse* (2021).

**Agent names.** `jB-b02-c1` = judgements, sheet B, batch 2, analyst 1; `cA-b03-adj` = conflicts, sheet
A, batch 3, adjudicator; `tB-b04-c2` = tags, sheet B, batch 4, coder 2.

**Totals.** 31 clarifications (part 1), 16 method questions (part 2; the last one was found while
checking, not raised by an agent), 3 editorial fixes outside the triage (part 3).

---

## 0. Do the sheets carry the rulings already made?

| Ruling | Carried in sheet B? |
|---|---|
| Facts 3 (coders never open the entries) | judgements §0 and tags G8 yes; conflicts.md has no line (the prompt says it). Fine. |
| Conflicts and tags 2 (`hereditary_disease` only for an inherited disease; infections are `engineered_pathogens`) | **Partly.** `tags.md` still says "a disease or condition … named as a disease or not" and sends infections to `pandemic` only. See clarification 20. |
| Conflicts and tags 3 (genetic thread: responses and topic-only disputes off) | Yes, conflicts §3, with a typo ("is context Not either"): part 3. |
| Conflicts and tags 4, judgements 2 (scientist `description`; everyone who does or orders a genetic act; `expertise` kept) | Yes in judgements §10; **the format lags**: its §1 table and the example records lack `expertise` and `description`. See clarification 4. |
| Judgements 3 (D5b) | Yes, judgements §9 D5b. |
| Tags trial (2026-12-16): `nature_nurture` derived from the AC-H1 entries | Not stated in `tags.md`; see clarification 7. |
| Series dossiers 14: an agent is a weapon only when made as one; a lab super-soldier is a bioweapon | Not in `tags.md`; see clarification 21. |

---

## Part 1. Clarifications (ranked by works touched)

Each: file and section; the problem; who hit it; the exact wording.

### 1. Judgements sheet names conflict fields that sheet B does not write (19 works)

**File:** `judgements.md` §2 J1, §3, §4 note; `judgements_format.md` after the derivation table.
**Problem.** The judgements sheet was written for the format-A conflict input (`other.cited` with
`pole_1`, `pole_2`, `violation`; `other.situation`), as `notes.md` item 6 says. Sheet B conflicts write
`other.pole_cites` (a list, one object per pole) and, for MV and NV, `other.cites`, and have no
`situation`. Ten analysts had to guess that `pole_cites` carries and `cites` does not. Two pointers send
analysts to `notes.md`, which they may not open. (The derivation script, `derive_common.py`, also reads
`other.cited` and `situation`, so with B conflicts no pole cite is ever recomputed as carried and
`identity_stance` is always `unmarked`: a code fix, not a sheet edit; see method question 16.)
**Hit by:** jB-b01-c1, jB-b01-c2, jB-b02-c1, jB-b04-c1, jB-b05-c1, jB-b06-c2, jB-b07-c1, jB-b07-c2,
jB-b08-c1, jB-b08-c2 (She Demons, Visitor, Virus, Neon City, Spy, Doomsday, Red Virgin, Clone High,
Painkiller Jane, Lottery, Mouse).

- J1, old: "its `violator`, or a pole's `other.cited`? [3 §9.1]"
  new: "its `violator`, or the pole's lists in `other.pole_cites`? (an MV's or NV's `other.cites` does
  not count: §4) [3 §9.1]"
- §3, row `poles[]`, last cell, old: "a pole's `bearers`, `acts` and `other.cited` carry the pole's value"
  new: "a pole's `bearers`, `acts` and its lists in `other.pole_cites` carry the pole's value"
- §3, row `other.cited`, replace the whole row with two rows:
  "| `other.pole_cites` (MT, WK, AC) | per pole, in pole order: `relations` (`"A relation B"`) and
  `abstract` ids | carry the pole's value |"
  "| `other.cites` (MV, NV) | `relations` and `abstract` ids of the violation | carry nothing: §4 note |"
- §3, row `other.situation` (AC): delete until conflicts B records it (method question 16 decides).
- §4 note, old: "MV `other.cited.violation` lists are not named by [3 §9.1–9.2] as carrying: judge
  those elements from the facts (see `notes.md`)."
  new: "An MV's or NV's `other.cites` carries nothing [3 §9.1–9.2]. Judge its elements from the facts
  only when J6 asks: they are in the minimum set, or they matter to the work's perspective on genetics.
  Otherwise leave them out. The same applies to what an AC entry cites."
- `judgements_format.md`, old: "D1 (starting value), D9 (backstory), D11 ("on a product"), D13 (both
  ways), D14 (not judged), D17 (counting) and D20 (which values are pooled) are readings of terse rules:
  see `notes.md`."
  new: "D1 (starting value), D9 (backstory), D11 ("on a product"), D13 (both ways), D14 (not judged),
  D17 (counting) and D20 (which values are pooled) are readings of terse rules in the judgements
  document; the table states them in full."

### 2. Who is a "practitioner" and gets a participant direction (13 works)

**File:** `judgements.md` §9, first paragraph.
**Problem.** §9 says "every judged maker, sponsor or other practitioner" without a test; the format's D9
has one (agent or instigator of a genetic action). Analysts gave or withheld directions to the agents of
`argue` and `reveal` acts, to buyers, to a brother whose refusal is coded as a stopped `care`, and to
institutions, each in their own way. Tier 3 of the count changes with it.
**Hit by:** jB-b01-c2, jB-b03-c2, jB-b06-c1, jB-b06-c2, jB-b07-c1, jA-b01-c2, jA-b02-c1, jA-b02-c2,
jA-b04-c2, jA-b06-c1, jA-b08-c2 (Dobie, Miss Beautiful, Visitor, Virus, Molly, Spy, Doomsday, DBS2,
TZ8, Red Virgin, Painkiller Jane, Lottery, Mouse).

- Old: "and every judged maker, sponsor or other practitioner** (one who only refuses a genetic treatment
  or its funding, for reasons other than heredity, is not a practitioner)."
  New: "and every judged maker, sponsor or other practitioner** (a practitioner is an agent or
  instigator of a genetic action in the fact coding, lay or not: the format's D9. A participant whose
  only acts are `argue` or `reveal` is not one. Nor is one who only refuses a genetic treatment or its
  funding, for reasons other than heredity, even when the facts code the refusal as a stopped genetic
  act)."

### 3. MV `violator`, `victims` and `acts`: who and which (12 works)

**File:** `conflicts.md` §7, rows `violator, victims` and `acts`.
**Problem.** Analysts differed on every part of this: whether co-agents, instigators and group members are
violators; whether grieving kin, the threatened, a population's named member, or a violator killed by
his own threat are victims; what to do when the harmed party is not a participant (the public, the order
of kinds). They also differed on whether a made threat's own harming acts, an announcing `argue` or
`reveal`, or an act whose agent is `contested` go in `acts`. `acts` carries `condemned` into the
judgements, so the last point also changes judged values: a virus's agentless act was carried
`condemned` in *Virus* and *The Lottery*.
**Hit by:** cB-b01-adj, cB-b02-c2, cB-b03-adj, cB-b03-c1, cB-b03-c2, cB-b06-adj, cB-b07-adj,
cB-b08-adj, cB-b08-c2, cA-b01-adj, cA-b02-adj, cA-b03-adj, cA-b03-c1, cA-b03-c2, cA-b05-c2,
cA-b06-c2, cA-b08-adj, jA-b01-c1, jA-b01-c2, jA-b07-c1 (She Demons, Visitor, Virus, Neon City, Spy,
DBS2, TZ8, Mommy's, Clone High, Painkiller Jane, Lottery, Mouse).

- Row `violator`, `victims`, old: "MV: violator ids, victim ids; NV: `violator: []`, victims; else `[]`"
  new: "MV: violator ids, victim ids; NV: `violator: []`, victims; else `[]`. Violators: the agents and
  instigators of the acts in `acts`; a member of a group already listed only when it acts in a scene of
  its own. Victims: the patients of those acts with a harm outcome, and those the work shows harmed as
  their result (`caused_by`). For a population, its id, not a named member, unless that member's own
  harm is shown in a scene. Kin who only grieve and people only threatened go in `evidence`. A violator
  killed by his own threat is not a victim (that is his `outcome`); one harmed by a co-violator is.
  MV-received_order: the beings the work shows harmed by the making. `[]` when there are none, or when
  those harmed are not a participant (the public)."
- Row `acts`, old: "MV: the violating acts (incl. an omission);"
  new: "MV: the violators' own violating acts (incl. an omission). For a made threat these are its
  making and its release; the threat's own harming acts go in `evidence.actions`. An `argue`, a
  `reveal` or an announced plan goes in `evidence` unless the speech is itself the harm (a lie, a
  threat). An act whose agents are `contested` or `not_stated` goes in `evidence` only;"

### 4. Scientists' records: `not_applicable`, groups, thin sources, units, format (12 works)

**File:** `judgements.md` §10; `judgements_format.md` §1 table, `<scientist>`, example.
**Problem.** §10 says "the rest are `not_applicable`", but the format's values for `weighs_people_first`
are only `yes|no|not_shown`. Analysts wrote `not_shown`, `no` or `yes` for scientists who do no genetic
work. "Three to six sentences … as a person" does not fit organisations (NICO, Heliogenics, the DOH,
LexCorp), and cannot be met for off-screen makers who have one line. Series coded in units had no rule for
a scientist who does genetic work in one unit only. The format's §1 table and example records lack
`expertise` and `description` (rulings 4 and judgements 2), and the example gives Malcolm, who does no
genetic work, `weighs_people_first: "no"`.
**Hit by:** jB-b01-c1, jB-b01-c2, jB-b02-c1, jB-b02-c2, jB-b03-c1, jB-b03-c2, jB-b05-c1, jB-b05-c2,
jB-b06-c1, jB-b06-c2, jB-b07-c1, jB-b07-c2, jB-b08-c1, jB-b08-c2, jA-b05-c1 (Miss Beautiful, Virus,
Molly, Spy, Doomsday, Another World, DBS2, TZ8, Clone High, Painkiller Jane, Lottery, Mouse).

- §10, old: "`not_shown`: no such choice is shown; the script rates only those who do genetic work, the
  rest are `not_applicable`)"
  new: "`not_shown`: no such choice is shown · `not_applicable`: the participant does no genetic act
  (in this unit); the script rates only those who do genetic work)"
- §10, after "Use the work's own terms; never a label from a list." add: "For a group or organisation,
  describe how the work presents it as an agent (what it does and why, how the story treats it, how it
  ends), not as a person. When the sources hold less than three sentences on someone, write what they
  hold and say so. In a series coded in units, a participant gets one record per unit where it appears;
  in a unit where it does no genetic act, `description` and `weighs_people_first` are `not_applicable`."
- Format §1 table, old: "scientists' inputs: `weighs_people_first`, `turn_after`"
  new: "scientists' inputs: `expertise`, `weighs_people_first`, `turn_after`, `description`"
- Format `<scientist>`, old: `"weighs_people_first": "yes"|"no"|"not_shown"`
  new: `"weighs_people_first": "yes"|"no"|"not_shown"|"not_applicable"`
- Format example: add `"expertise": "scientist", "description": "…"` to WU's record; MA's record:
  `"weighs_people_first": "not_applicable"`, `"description": "not_applicable"`.

### 5. MV `outcome` when fates are untold, shared or reversed (9 works)

**File:** `conflicts.md` §7, family MV.
**Problem.** `outcome` is defined by the violators' fates. The works often stop the violation without
saying what became of the violator: a weapon recovered while its unseen makers vanish, makers who die in
the crash that releases their virus, a narrator-murderer whose fate is never shown. Analysts chose
`defeated`, `prevails`, `no_ending` or `mixed` with a `not_stated` violator. They also differed on
whether a later violation by the same violator changes the outcome, and on whether regret over one
violation redeems another.
**Hit by:** cB-b01-c1, cB-b01-c2, cB-b02-c1, cB-b02-c2, cB-b03-adj, cB-b04-adj, cB-b04-c1, cB-b04-c2,
cB-b07-c1, cB-b07-c2, cB-b08-adj, cA-b01-c1, cA-b02-c1, cA-b02-c2, cA-b03-c2, cA-b04-adj, cA-b06-c2,
cA-b07-c2 (She Demons, Virus, Spy, Doomsday, Another World, Red Virgin, Lottery, Mouse, Painkiller Jane).

- At the end of the MV row's text (after "`torn` `yes` when the violator's hesitation is shown [`no`]")
  add: "Reading `outcome`: the violation stopped (the weapon recovered, the plan foiled, the violators
  killed by their own threat, or exposed) → `defeated`, even when a violator's fate is not told. The
  violation done and no punishment shown → `prevails`. `mixed` only for fates the story states and that
  differ in kind. A violator whose fate is not given does not make the outcome `mixed`: name it in
  `doubts`. A later entry's acts by the same violator do not change this entry's outcome. `redeemed`
  only when the regret shown concerns this entry's acts."

### 6. Fates: which action ends the story; `fate_just` cues (8 works)

**File:** `judgements.md` §7.
**Problem.** Several deaths have no `story_end` in the facts (DBS2's crew, TZ8's crew, *Another World*'s
confessor), and one `story_end` points at the wrong act (Ba-reum in *Mouse*). Analysts recorded fates
from the killing act, or recorded none. The MV `defeated` cue for `just: yes` misfires when the defeat
is a crime by other villains (*The Lottery*: the President assassinated by plotters). The cue for an
animal's escape that the work neither celebrates nor punishes was read three ways.
**Hit by:** jB-b03-c1, jB-b03-c2, jB-b05-c2, jB-b07-c1, jB-b07-c2, jB-b08-c1, jB-b08-c2, jA-b03-c1,
jA-b04-c2, jA-b08-c2 (Another World, DBS2, TZ8, Mommy's, Red Virgin, Clone High, Lottery, Mouse).

- After "name the ending action and record two separate values with evidence." add: "The ending action
  is the act that ends the participant's story in the fact coding (`story_end`). When the facts give none,
  or a wrong one, but a coded act plainly ends the story (a killing), use that act and add a doubt. With
  no such act: no fate, and a doubt."
- In the evidence paragraph, after "`prevails` to the escape `just: no` unless the work celebrates it;"
  add: "a defeat that comes as another wrongdoer's crime (a violator assassinated by plotters) points
  neither way;". After the paragraph, add: "`fate_just: unmarked` when the work frames the ending as
  neither deserved nor undeserved (an animal's escape it neither celebrates nor punishes)."

### 7. `nature_nurture` (tag): the same threshold as the AC-H1 contest (8 works)

**File:** `tags.md` §3, row `nature_nurture`.
**Problem.** Coders read the row loosely or strictly. Cases: a professor's line that heredity "is not the
only factor", a list of possible causes ("genetic, environmental, chemical"), clones under pressure to
live up to their originals, a critic's "bad seed", and an experiment that tests gene carriers raised
apart. The tag is to be derived from the AC-H1 entries (ruling after the tags trial), so the hand-coded
calibration should use the conflicts threshold. Disagreeing cells: *Clone High*, *Mouse*, *Mommy's*,
*Dobie*.
**Hit by:** tB-b01-c1, tB-b01-c2, tB-b02-c2, tB-b03-c1, tB-b03-c2, tB-b04-c2, tB-b06-c2, tA-b01-c1,
tA-b01-c2, tA-b02-c2, tA-b03-c1, tA-b06-c2 (Dobie, Doomsday, Clone High, Painkiller Jane, Mouse,
Mommy's, Red Virgin, Kevin).

- Yes, old: "the work sets heredity against upbringing or environment as the question of what makes
  someone (*Trading Places*, *Bedtime for Bonzo*, *The Bad Seed*)"
  new: "the work sets heredity against upbringing or environment as the question of what makes someone:
  each side argued in a scene, or the plot tests one against the other (twins or swapped babies raised
  apart) (*Trading Places*, *Bedtime for Bonzo*, *The Bad Seed*)"
- Not, add: "a passing qualification ('not the only factor'), a list of possible causes, or a critic's
  reading → `no`; heredity set against will alone (living up to an original) → `no`"

### 8. MV-received_order beside a made threat: what "the making is condemned" needs (7 works)

**File:** `conflicts.md` §6.2, row NV / MV / MT.
**Problem.** "+ MV-received_order if the making is condemned" has no bar. It was coded on a single "play
god" or "God complex" line, on the maker's own "I am God", and on "the catastrophe follows". It was
also left out on the §3 "all" threshold. This was the most frequent presence disagreement on both sheets.
**Hit by:** cB-b01-adj, cB-b03-c1, cB-b03-c2, cB-b07-adj, cB-b07-c1, cB-b07-c2, cA-b01-adj, cA-b01-c2,
cA-b03-adj, cA-b03-c1, cA-b07-adj, cA-b06-c1, cA-b06-c2 (She Demons, Virus, Another World, DBS2, TZ8,
Lottery, Painkiller Jane).

- Old: "a made or released threat (a laboratory virus) → MV-welfare by its makers (+ MV-received_order if
  the making is condemned)"
  new: "a made or released threat (a laboratory virus) → MV-welfare by its makers (+ MV-received_order
  only when someone the work does not condemn names the making wrong in itself, apart from its danger,
  in a scene of its own, as for MT-A1 (§3). The violator's own 'I am God' is his claim; a single line
  carries nothing (§3, all); a making condemned for what it may do is MV-welfare or MV-security)"

### 9. `military`: armed forces against agencies and announced plans (7 works)

**File:** `tags.md` §4, row `military`.
**Problem.** Coders split on a navy strike at the climax, a defence or intelligence agency, the CIA, a
covert government team, a board that wants a clone army, and a military takeover only announced or
refused. This was the most frequent tag disagreement on sheet B (*Miss Beautiful*, *Another World*,
*The Lottery*).
**Hit by:** tB-b01-c1, tB-b01-c2, tB-b03-c2, tB-b04-c1, tB-b05-c1, tB-b05-c2, tA-b01-c1, tA-b01-c2,
tA-b02-c2 (She Demons, Miss Beautiful, Spy, Another World, Clone High, Painkiller Jane, Lottery).

- Yes, old: "the military as an actor that drives the plot: an army programme, soldiers who act on the
  main story (*Outbreak*)"
  new: "the armed forces (army, navy, air force, a defence ministry or its weapons programme) as an
  actor that drives the plot: an army programme, soldiers or a strike that act on the main story
  (*Outbreak*); a body that wants made soldiers for war counts"
- Not, old: "one character who is a soldier, or troops in the background → `no`"
  new: "one character who is a soldier, or troops in the background; an intelligence, police or
  civilian agency (the CIA, a health department, a covert team) the work does not tie to the armed
  forces; a military plan only announced, refused or never acted on → `no`"

### 10. A redeemed violator's starting value, and what `after` means (6 works)

**File:** `judgements.md` §2 J4; §8.
**Problem.** J4 says "not pre-filled: J6, usually with a change", without the starting value. Analysts
used `condemned`, `contested` or the whole-story value. They also differed on whether an MV `defeated`
or `not_stated` beside a `redeemed` entry still carries. §8's `after` ("the last action before it") was
read as the triggering act by some analysts and as the act before it by others; in series, orders are
not in story time.
**Hit by:** jB-b01-c2, jB-b02-c1, jB-b02-c2, jB-b03-c2, jB-b06-c1, jB-b06-c2, jB-b08-c1, jB-b08-c2,
jA-b03-c1, jA-b03-c2, jA-b08-c1, jA-b08-c2 (Visitor, Doomsday, Mommy's, Painkiller Jane, Mouse, Dobie).

- J4, Yes cell, old: "not pre-filled: J6, usually with a change (§8)"
  new: "not pre-filled: judge it (J6) at its value over the violating acts (usually `condemned`), with a
  change (§8) to the value the work gives it after the turn. An `outcome` `defeated` or `not_stated` is
  not redeemed. A redeemed entry carries nothing to that violator, but other entries citing it still
  carry (J2 if they differ)"
- §8, after "`because_of` (contributing orders, and/or `development`, or `not_stated`)." add: "The
  change comes after the act that brings it, so `after` is that act's order when it is coded (it goes in
  `because_of` too). When the turn has no coded act, `after` is the last coded act before it in story
  time (in a series, orders do not always follow story time), and `because_of` is `["development"]`."

### 11. `vice`: tyranny or coercion; exploitation, objectification or cruelty (6 works)

**File:** `conflicts.md` §4, after the goods table.
**Problem.** The vice lists name near-synonyms without a test. Coders differed on: a mother who both rules
her daughter's life and blackmails a maid; two of three MV-dignity entries in *Painkiller Jane*;
`cruelty` guessed for a threat made to win a role and for killings that serve a plan. Whether `vice` may
stay `not_stated` was also unclear.
**Hit by:** cB-b03-adj, cB-b04-adj, cB-b06-adj, cB-b02-c1, cA-b03-c1, cA-b07-c2 (Red Virgin,
Painkiller Jane, Mommy's, TZ8, Neon City, Lottery).

- After "A free choice that harms only oneself is freedom or welfare, not dignity." add: "Vices that look
  alike: `tyranny` is a standing rule over someone's life, `coercion` a force or threat that brings about
  one act; `exploitation` is use for a gain (marrow, labour, data), `objectification` keeping or handling
  someone as a thing without a use, `cruelty` harm sought for its own sake. When none fits, `vice` is
  `not_stated` (◦), with a doubt." (Killing as a means: method question 10.)

### 12. AC-H1: two forces needed; composite poles; `together` and `open` (6 works)

**File:** `conflicts.md` §3 (new row), §5 AC-H1, §7 `borne_out`.
**Problem.** (a) Where heredity is asserted and nothing is set against it (*She Demons*, *The Visitor*),
one analyst coded AC-H1 with an empty pole 2 and others coded nothing. (b) Only `nature+nurture` against
`will` is named as a composite; `nurture+will` was written and refused. (c) The facts' `borne_out: mixed`
was read as `together`; a rigged test and comic echoes were read as the story world. (d) A second test of
the same claim (twins in *Painkiller Jane*) became a second entry for one analyst.
**Hit by:** cB-b01-adj, cB-b01-c1, cB-b01-c2, cB-b05-adj, cB-b05-c1, cB-b05-c2, cB-b06-adj,
cB-b06-c2, cA-b01-adj, cA-b01-c1, cA-b01-c2, cA-b05-adj, cA-b05-c2, cA-b06-c2 (She Demons, Visitor,
Dobie, Clone High, Painkiller Jane, Mouse).

- §3, add a row after `AC-H1 luck`: "| AC-H1 | two forces set against each other, each argued in a scene
  or shown by a test the plot sets up; a claim no one opposes (heredity asserted, nothing set against it)
  is the facts' idea, no entry; a second test of a claim already coded, with the same answer, is a new
  bearer of that entry | [6 §6] |"
- §5, AC-H1 row, old: "the forces set against each other, in the order `nature`, `nurture`, `luck`,
  `will`; nature and nurture both against will → pole 1 `nature+nurture`"
  new: "the forces set against each other, in the order `nature`, `nurture`, `luck`, `will`; several
  forces on one side joined by `+` in that order (`nature+nurture` against `will`; `nature` against
  `nurture+will`)"
- §7 `borne_out`, after the AC-H1 values add: "`together` only when the story shows two forces each doing
  part of the making; the facts' `borne_out: mixed` is not by itself `together` (the appendix maps
  `decided_by` to forces). A test the plot rigs, or an outcome never shown → `open`. A character's
  statement, a dream, a vision or a gag that echoes the claim is not the story world."

### 13. Pregnancy and babies in backstory, and animals (5 works)

**File:** `tags.md` §4, row `pregnancy_babies`.
**Problem.** Coders split on a birth shown only in backstory or flashback (*Kevin*, a disagreeing cell),
on a narrated conception (*Red Virgin*) and on an animal's pregnancy that drives the climax (*Deep Blue
Sea 2*'s shark pups).
**Hit by:** tB-b01-c2, tB-b02-c1, tB-b02-c2, tA-b02-c1, tA-b02-c2 (Kevin, DBS2, Red Virgin, Neon City,
Degrassi).

- Yes, old: "pregnancy, birth, babies, fertility clinics (*Junior*, *Godsend*)"
  new: "pregnancy, birth, babies, fertility clinics, human or animal, acting in the main plot (*Junior*,
  *Godsend*; the shark pups of *Deep Blue Sea 2*)"
- Not, old: "children past infancy → `no`"
  new: "children past infancy; a birth or infancy only in backstory or flashback, setting up an older
  child's story → `no`"
  (Including animals is a reading of the tag's name; if the curator wants humans only, write "human".)

### 14. `whose`: from whose side; counted and outside poles; a hidden minority (5 works)

**File:** `conflicts.md` §7, `whose` paragraph.
**Problem.** "Seen from the agent who chooses or acts" was read from the protagonist's view for a pole
whose bearers are others (*Molly*). The list does not say which of `many_people`, `strangers` and
`community` fits a counted MT-B3 pole, which value fits a teammate, or which `others` fits a hereditary
minority living among the public.
**Hit by:** cB-b01-adj, cB-b02-adj, cB-b06-c1, cB-b06-c2, cA-b02-c2 (Miss Beautiful and Virus, Molly,
Painkiller Jane, Degrassi).

- Old: "Say who holds the good, seen from the agent who chooses or acts:"
  new: "Say who holds the good, seen from the pole's own bearers (the agent who chooses or acts for that
  pole), not from the protagonist:"
- After the special lists, add: "In MT-B3, `one_person` or `many_people` (counted), or `community` when
  those at risk are the agent's own community; `strangers` is for B1. A teammate or colleague alone is
  `one_person`. MT-B1 `others`: `community` also for a group set apart by birth that lives among the
  agent's society (a hunted hereditary minority)."

### 15. One element on both poles of one entry (4 works)

**File:** `judgements.md` §4.
**Problem.** §4 covers a participant bearing both poles, not an act, relation or idea cited on both
(the "preventive killing" practice in *Miss Beautiful*'s MT-B3; ID1 in *Painkiller Jane*; K5 in *Mouse*;
a sibling relation in *Molly*). Analysts called it a clash, carried `contested`, or judged it from the
facts. The derivation script returns `no_rule` for it.
**Hit by:** jB-b01-c1, jB-b01-c2, jB-b02-c2, jA-b06-c1, jA-b06-c2, jA-b08-c1, jA-b08-c2 (Miss
Beautiful, Molly, Painkiller Jane, Mouse).

- Old: "| MT, one participant bearing both poles | that participant → `contested`, whatever the answer |"
  new: "| MT, one element on both poles (a participant bearing both; an act, relation or abstract cited on
  both) | that element → `contested`, whatever the answer; `entries` names the entry; not a clash |"
  (The validator and `derive_common.py` would follow.)

### 16. Minimum set: "a harm outcome" means a coded one (4 works)

**File:** `judgements.md` §6, minimum set.
**Problem.** Acts whose harm the facts left uncoded (Stark's revenge in *Neon City*, the self-destruct
that kills the sharks in *DBS2*) were flagged `minimum_set: yes` by some analysts and not by others. A
harm to the agent itself (*Dobie*, act 6) was also unclear. The validator checks the flag.
**Hit by:** jB-b01-c2, jB-b02-c2, jB-b03-c1, jB-b08-c2, jA-b02-c2 (Dobie, Neon City, DBS2, Mouse).

- Old: "each action whose agent is a protagonist or antagonist and that has a harm outcome for another
  participant, genetic or not;"
  new: "each action whose agent is a protagonist or antagonist and that has, in the fact coding, a harm
  outcome for another participant, genetic or not (a harm only to the agent itself does not count; an
  act whose harm the facts left out is judged if it matters, with `minimum_set: no` and a doubt);"

### 17. `heredity`: a clone's link to its original; ancestry (4 works)

**File:** `tags.md` §3, row `heredity`.
**Problem.** Sheet A routes "a clone's identity with its original" to `cloning`; sheet B does not, and
both B coders tagged *Clone High* `heredity` while both A coders did not. Ancestry revealed by a test
(*Mommy's*) and a eugenic plan (*Red Virgin*) were borderline.
**Hit by:** tB-b02-c1, tB-b03-c2, tA-b03-c2, tA-b02-c2 (Clone High, Mommy's, Red Virgin, Spy as a
disagreeing cell).

- Not, old: "a DNA test used only to identify someone → `dna_identification` only"
  new: "a DNA test used only to identify someone → `dna_identification` only; a clone's link to its
  original → `cloning` only"
- Yes, add at the end: "; descent that drives the plot counts (a royal line revealed by an ancestry test)"

### 18. `escape`: people, accidents, a creature dug up (4 works)

**File:** `tags.md` §4, row `escape`.
**Problem.** Coders split on people made by experiment who break out of detention (*Painkiller Jane*), a
weapon that "got out of hand" (*Another World*), a virus released in a plane crash (*Lottery*), and a
creature freed by a mining dig (*Doomsday*, a disagreeing cell on A).
**Hit by:** tB-b02-c2, tB-b04-c1, tB-b04-c2, tA-b02-c2, tA-b04-c1, tA-b05-c1, tA-b05-c2 (Painkiller
Jane, Another World, Lottery, Doomsday).

- Yes, old: "a creation or organism escapes containment, from a lab or anywhere else"
  new: "a creation or organism (people made or changed by an experiment included) escapes containment,
  from a lab or anywhere else, or a made agent gets out by accident (a leak, a crash, 'got out of hand')"
- Not, old: "a creature released on purpose → `no` (still `bioweapon` if a weapon)"
  new: "a creature released on purpose, or freed by someone who did not know it was there (dug up) →
  `no` (still `bioweapon` if a weapon)"

### 19. Thin presence: one-line decisions, unchosen mercy, harms the facts left out (3 works)

**File:** `conflicts.md` §3, rows `all` and `MV`.
**Problem.** Entries were built on a decision voiced once and dropped (*Painkiller Jane*: "We're going to
have to kill Jane"), on a mercy pole where a standoff simply ends (*Neon City*), and on a neighbouring
act with a different harm when the facts lack the weighed one (*Mouse*: a shooting cited for a name
blackened by heredity).
**Hit by:** cB-b02-adj, cB-b02-c1, cB-b02-c2, cB-b06-adj, cB-b08-adj, cA-b08-adj (Neon City,
Painkiller Jane, Mouse).

- Row `all`, old: "a single warning, a line about a fate, a threat never carried out, an objection only
  implied by a reply carry nothing"
  new: "a single warning, a line about a fate, a threat never carried out, an objection only implied by
  a reply, a decision or plan voiced in one line and dropped, a sparing no one chooses (a standoff that
  simply ends) carry nothing"
- Row `MV`, add at the end: "; the violating act must be in the fact coding, with a harm to the good
  coded: when the work weighs a harm the facts left out, write a doubt, not an entry resting on a
  neighbouring act"

### 20. `hereditary_disease`: carry the ruling (3 works)

**File:** `tags.md` §3, row `hereditary_disease`.
**Problem.** The ruling (phase-1 conflicts and tags, 2) limits the tag to an inherited disease and sends
infections to `engineered_pathogens`. The row still says "a disease or condition … named as a disease or
not". Coders split on a power-giving aberration (*Painkiller Jane*), a "psychopath gene" (*Mouse*, both
disagreeing cells) and a "mutant" label with no inheritance (*Neon City*).
**Hit by:** tB-b01-c1, tB-b01-c2, tB-b04-c1, tB-b04-c2, tB-b06-c1, tB-b06-c2, tA-b01-c2, tA-b04-c1,
tA-b04-c2, tA-b06-c1, tA-b06-c2 (Neon City, Painkiller Jane, Mouse).

- Yes, old: "a disease or condition the work presents as inherited or genetic, named as a disease or not
  (a "tainted blood"), drives the plot"
  new: "an illness or disorder the work presents as inherited or genetic, named as a disease or not (a
  "tainted blood"), drives the plot"
- Not, old: "an infectious disease → `pandemic`"
  new: "an infection, natural or made → `pandemic` / `engineered_pathogens`; a power, or a behaviour the
  work presents as inherited but not as an illness → `heredity` (or `mutants`)"

### 21. `bioweapon`: the aim of the making decides; made soldiers (3 works)

**File:** `tags.md` §3, row `bioweapon`.
**Problem.** Coders split on a creature built as a weapon (*Doomsday*: B1 no, B2 yes), a clone army
planned as soldiers (*Clone High*), and a sterility virus built for population control, released in a
crash and called "a weapon" (*Lottery*). The curator's ruling (series dossiers, 14) says an agent is a
weapon only when made as one and that a lab super-soldier is a bioweapon.
**Hit by:** tB-b01-c2, tB-b03-c1, tB-b03-c2, tB-b05-c1, tB-b05-c2, tA-b01-c1, tA-b05-c2 (Doomsday,
Clone High, Lottery).

- Yes, add at the end: "; the aim of the making decides, however the agent is released (a virus built as
  a weapon that escapes in an accident is still one); a person or creature engineered to be a soldier or
  weapon counts (a super-soldier, a clone army raised for war)"
- Not, add: "; an agent made for another aim and only called a weapon by a character → `no`"

### 22. `predictive_testing` and `dna_identification`: classifying tests, ancestry tests (3 works)

**File:** `tags.md` §3, rows `predictive_testing`, `dna_identification`.
**Problem.** A DNA test that classifies someone as a Neuro and decides detention (*Painkiller Jane*), a
consumer ancestry test that reveals royal descent (*Mommy's*, disagreeing cells on both tags), and a
screening of surrogates (*Lottery*) fell between the two.
**Hit by:** tB-b04-c1, tB-b05-c2, tA-b02-c1, tA-b02-c2, tA-b04-c2, tA-b05-c2 (Painkiller Jane,
Mommy's, Lottery).

- `predictive_testing`, Yes, add: "; a test that classifies people by their genes to decide what is done
  to them (a screen deciding who is detained)"
- `dna_identification`, Yes, old: "identifying a person by DNA: forensics, paternity, relatives, remains"
  new: "identifying a person by DNA: forensics, paternity, relatives, ancestry, remains"
  Not, add: "; a test that classifies by genetic status → `predictive_testing`"

### 23. Bearers: by the act's purpose; AC stance; goods a premise implies (3 works)

**File:** `conflicts.md` §7, row pole `bearers`, `acts`.
**Problem.** Analysts placed an act on a pole by its mechanism instead of its aim. *Mouse*: OZ's
engineered "trigger" was put on nurture by one analyst and on nature by the other, although it was meant
to prove the gene. Analysts made a speaker who only denies the nature claim a bearer of `will` (*Clone
High*: Abe's "not fit to be president"). They also added a good to a pole because the premise implies it
(*Mouse*: freedom on the mothers' pole).
**Hit by:** cB-b05-adj, cB-b08-adj, cA-b05-adj, cA-b08-adj (Clone High, Mouse).

- Append to the row: "Place an act on the pole its coded `purpose` (or motive) serves, even if its means
  concede something to the other pole; one act goes on both poles only in a dilemma whose dossier line
  shows both aims. In AC, a speaker who denies the claim bears the other pole only when arguing for that
  pole's force; a bare denial is evidence. A good joins a pole's `value` only when a bearer argues or
  acts for it in a scene; a premise that implies it is not enough."

### 24. `animal_experimentation`: what "ethically questioned" needs (3 works)

**File:** `tags.md` §3, row `animal_experimentation`.
**Problem.** Coders split (disagreeing cells *TZ8*, *Mouse*) on whether one objection, or experiments
shown as secret wrongdoing, make the work question them.
**Hit by:** tB-b02-c2, tB-b06-c2, tA-b02-c2 (TZ8, DBS2, Mouse).

- Yes, old: "cruel or ethically questioned experiments on animals (*The Island of Dr. Moreau*)"
  new: "cruel or ethically questioned experiments on animals: a character objects in a scene, or the
  work shows them as a wrong (cruelty, secrecy it condemns) (*The Island of Dr. Moreau*)"

### 25. Tests that only identify (directions, D2) (2 works)

**File:** `judgements.md` §9 D2.
**Problem.** A consumer ancestry test that sets the story off (*Mommy's*) and DNA tests that feed a
chipping programme (*Painkiller Jane*) were given `0` by D2 or `1` by D5/D7.
**Hit by:** jB-b03-c2, jB-b06-c2, jA-b03-c2, jA-b06-c2 (Mommy's, Painkiller Jane).

- Old: "a test used only to identify?"
  new: "a test used only to identify a person or their kin (its result says who someone is or whose they
  are; a test whose result classifies people by heredity or feeds a programme, such as a screen deciding
  who is chipped, goes to D5 or D7)?"

### 26. `framing_disputed`: who must voice the other framing (2 works)

**File:** `conflicts.md` §7, `other.framing_disputed`; adjudicator prompt.
**Problem.** A closing narration that calls the killer octopuses "the true inheritors of the Earth" was
read as a dispute (*TZ8*). A violator's own "I'm not playing god" was also read as one, while the
heroine's half-concession ("Phillips was right") was not (*Painkiller Jane*). The adjudicator's `issue`
list has no value for it.
**Hit by:** cB-b03-adj, cB-b03-c1, cB-b03-c2, cA-b06-adj, cA-b03-c1, cA-b03-c2 (TZ8, Painkiller Jane).

- Append to the row: "The other framing must be voiced by someone the work does not condemn: the
  violator's own defence is `claimed_good`, and a closing narration that recasts the outcome is not a
  dispute unless it argues the act was right."
- `runs/codification/trial100/prompts/conflicts_adjudicator.md`, the `issue` list: add
  `framing_disputed` and `other` (any other key of `other`: `whose`, `torn`, `remainder`, `by_omission`).

### 27. The hero's growth beside AC-H1 and the answer (2 works)

**File:** `conflicts.md` §0, last row.
**Problem.** A brother's acceptance of his sister as she is (*Molly*) is both the hero's growth and the
work's answer to an MT-A1 over the cure. In *Painkiller Jane*, Roberts tells Jane she is "part of us"
because he made her, and she then chooses the team: one analyst coded AC-H1, the other did not.
**Hit by:** cB-b02-c1, cB-b06-adj, cB-b06-c1, cA-b06-adj (Molly, Painkiller Jane).

- Old: "| Never coded: tragedy or melodrama, ideology, the hero's growth |"
  new: "| Never coded as an entry of its own: tragedy or melodrama, ideology, the hero's growth. The growth
  may still decide the answer of an entry coded on other grounds (a brother's acceptance answers an MT-A1
  over a cure). A claim that someone belongs to a group because of its making ('you're part of us') is
  not an account (AC-H1) |"

### 28. `mutants`: a label against a making; a mutation named once (2 works)

**File:** `tags.md` §3, row `mutants`.
**Problem.** *Clone High*'s rival school has engineered students its principal calls "mutants" (A: both
yes; B: both no). *Mouse* has one voice-over line on "mutated DNA" (B2 yes, the others no).
**Hit by:** tB-b03-c1, tB-b03-c2, tB-b06-c1, tB-b06-c2, tA-b03-c1, tA-b03-c2, tA-b06-c1 (Clone High,
Mouse).

- Not, old: "deliberate design of the trait → `genetic_engineering`"
  new: "deliberate design of the trait, even when characters call the designed people 'mutants' →
  `genetic_engineering` (or `human_enhancement`); a mutation named once in passing → `no` (G1)"

### 29. `gene_therapy`: a vector given to harm (2 works)

**File:** `tags.md` §3, row `gene_therapy`.
**Problem.** A sterilising virus inoculated into donors, which the dossier calls "treated", was tagged
`gene_therapy` by one coder (*Lottery*). A transfusion that restores a burnt face was tagged by another
(*She Demons*). Both are disagreeing cells.
**Hit by:** tB-b05-c2, tB-b01-c2 (cells), tA-b01-c1, tA-b01-c2 (Lottery, She Demons; Molly discussed).

- Not, add: "; a virus or engineered agent given to harm, not to treat → `engineered_pathogens`"

### 30. MT-D3 pole 2 lacks `belonging` (1 work, 3 analysts)

**File:** `conflicts.md` §5, MT-D3 row.
**Problem.** In *Dobie Gillis*, Zelda weighs her future children's brains (kin) against her love for
Dobie. MT-D1's pole 2 allows "belonging (a bond)"; MT-D3's does not. Two analysts coded `belonging` and
one coded `welfare`.
**Hit by:** cB-b01-c1, cB-b01-c2, cA-b01-c1, jB-b01-c2.

- Old: "| MT-D3 my family against me | my family's belonging or welfare · my freedom, welfare, esteem,
  integrity or cleanliness |"
  new: "| MT-D3 my family against me | my family's belonging or welfare · my freedom, welfare, esteem,
  integrity, cleanliness or belonging (a bond outside the family: a partner) |"

### 31. Units: K5 is run within the unit (1 work, 3 agents)

**File:** `conflicts.md` §0, units row.
**Problem.** In *Painkiller Jane* the team's case for hunting Neuros is granted across the series (the
Neuros of the week kill), but in "The Amazing Howie" it rests only on a rule ("every Neuro is
potentially dangerous"). One analyst kept the series' MT-B1 there; the other coded MV-freedom. §0 says
the key is run per unit, which implies the second.
**Hit by:** cB-b06-adj, cB-b06-c2, cB-b06-c1.

- Append to the row: "K5 too is run within the unit: a side granted elsewhere in the series but resting
  only on a rule in this unit makes a violation here."

---

## Part 2. Method questions (ranked by works touched)

### MQ1. How many MV entries: one per good, or one per aim? (10 works)

**Question.** One violator does several acts for one aim that harm different goods. Is that one MV (the
good dwelt on, others as beats; K7 "one entry per aim") or one MV per good (§5 "one code per good";
§6.1 "the other only if weighed in a scene of its own")? K7, K8 and §6.1 answer different questions, and
analysts merged or split in every work below.

- *Neon City*: in a mutated post-ozone world, the state's "Genetic Prosecutions" take children judged
  genetically unfit from their parents and sterilise or quarantine them. Stark's son was taken and died.
  One analyst coded one MV-freedom for the removal, sterilisation and quarantine. The other coded
  MV-belonging for the lost son and MV-freedom apart, and both added MV-welfare for the death.
- *The Red Virgin*: Aurora conceives Hildegart as a eugenic project, rules every hour of her upbringing,
  breaks up her love affair by framing the man, and shoots her when she breaks free. Coders produced
  freedom alone, freedom plus welfare, or dignity plus freedom plus welfare.
- *Mouse*: a secret organisation swaps two babies who carry a "psychopath gene" to see what each becomes.
  It then kills a family and witnesses to keep the experiment going and covers it up. That is one aim
  and three goods: dignity, welfare, knowledge.
- *Painkiller Jane*, Vonotek: Roberts controls Jane with a chip and uses her to free detained Neuros,
  who kill the agency's staff. Freedom, then welfare, for one aim.
- Also: *She Demons* (captivity beside use of the women), *Virus* (internment beside cover-up),
  *Doomsday* (the clone as a tool, beside the clone army), *DBS2* and *TZ8* (hubris beside harm),
  *Lottery* (an intended selective sterilisation beside the global one that happened).

**Options.** (A) One MV per good whose harm is weighed in a scene of its own: a scene about that good,
not a line inside a scene about another. Aims only split one good's acts into entries. (B) One MV per
aim; other goods are beats unless the work stages them apart. (C) One MV per violator and victim over
the whole story, coded by the good dwelt on.
**Recommendation: A.** It fits §5 and the three adjudicators' fixes (cB-b02-adj, cA-b04-adj,
cA-b06-adj). It keeps distinct harms visible in the counts. The scene test stops a line inside a quarrel
from creating an entry. Wording for K7's "Yes" cell: "violations: one entry per good harmed, each good's
harm weighed in a scene of its own (a scene about that good, not a line in a scene about another); within
one good, one entry per aim the work stages apart. One act harming two goods: §6.1."

### MQ2. `eugenics` (tag): at what scale, and must it aim to improve? (7 works)

**Question.** Does the tag need a programme that improves "a people", or does any selection or control
of reproduction for what is inherited count?

- *The Visitor*: a Satanist cult wants the mother of a girl with inherited alien powers to bear another
  such child, to breed the line.
- *Dobie Gillis*: after a lecture on heredity with bred mice, Zelda decides to marry for her future
  children's brains, which the sheet's own "mate refused" example covers.
- *Neon City*: a state sterilises and segregates people with genetic "flaws".
- *The Lottery*: a company makes a virus for secret, selective sterilisation to cut the population; the
  selection's criteria are never stated.
- *The Twilight Zone* "8": a scientist plans a germline edit to make "a new species of human".
- *The Red Virgin*: one woman designs one child as the model of a new humanity.
- Also *She Demons* (a disagreeing cell).

**Options.** (A) Any selection or control of reproduction for inherited traits, at any scale (a child, a
family, a cult, a state), with or without technology. Reduction with no inherited criterion → no.
Engineering a new human kind → `human_enhancement` / `genetic_engineering`, not `eugenics`. (B) Only
programmes that aim to improve a people, race or population.
**Recommendation: A.** It is the sheet's own wording plus the ruling that eugenics includes eugenics
without technology. *Lottery* → `no` unless the work names an inherited criterion.

### MQ3. Is the list of overrides in judgements §5 closed? (6 works)

**Question.** J5 says "clearly departs from its conflict (§5 cases)". Are the four cases the only
overrides allowed, or examples?

- *Painkiller Jane*, Neuros: the open MT-B1 over hunting and chipping Neuros carries `contested` to Jane,
  the heroine and voice of the freedom side. It also carries `contested` to Andre's quiet fitting of a
  blank chip to a harmless Neuro, which the work presents warmly. In Vonotek, a `compromise` answer
  carries `contested` to the rescue that achieves the compromise, which the work celebrates.
- *Mouse*: Choi, who runs the conspiracy and pushes the bill to abort gene carriers, is condemned as a
  person. Her argument for the bill still carries `contested` from the open MT-B3.
- *Mommy's Little Princess*: Julianna, a loving mother whose ancestry test sets off her daughter's royal
  delusion, bears both poles of an open MT-A2. §5 lets a both-pole bearer be endorsed, while §6 forbids
  endorsing a practitioner whose act brings the harm.
- *The Night They Took Miss Beautiful*: the agency men who plan to kill the hijackers' hostages
  along with them, to destroy a weapon virus, are carried `contested` as the losing pole of MT-B3. The
  protagonist damns them; one analyst overrode them anyway.
- Also *Dobie* (both leads bear both poles; the cost is comic) and *Degrassi* (sheet A: the heroine
  carried `contested` from a GM-food tension).

**Options.** (A) Closed: only the four cases. (B) Examples: any element that clearly departs may be
overridden, with its reason line, and every override is listed for the curator anyway. (C) Closed, with
three added cases: acts that achieve a compromise → `endorsed`; a condemned person on a pole of an open
tension → `condemned`; an idea the work's own AC entry refutes → `condemned`.
**Recommendation: B.** J5's test is "clearly departs", and overrides already go to the curator. Add the
three cases of (C) as examples, and say that §6's practitioner rule wins over the both-poles override
(*Mommy's*).

### MQ4. `claimed_good` for power, revenge, profit, a pretext (5 works)

**Question.** §7 gives `none` for "plain greed or cruelty"; the format adds `not_stated` "when the work
does not say". Power, revenge, escaping blame, profit, a stated pretext and an owner's claim over a made
being have no rule.

- *The Visitor*: the cult wants power through the child; one analyst wrote `none`, another `not_stated`.
- *The Accidental Spy*: an anthrax-like weapon made to be sold to "interested buyers": `none` against
  `possession`.
- *Superman: Doomsday*: Luthor raises a clone army to rule: `security` against `possession`.
- *The Red Virgin*: Aurora says she makes "the first free woman", the good she violates, and kills
  Hildegart as a flawed product. Is it `possession`, and may the claimed good equal the violated good?
- Also *Lottery* (A: sterilising "to save the planet": `security` or `welfare`) and *Neon City* (A).

**Options.** (A) `none` for greed (wealth for oneself), cruelty, power, revenge and escaping blame. A
good the violator claims, even as a pretext, is that good, and may equal the violated good. An owner's
claim over a made being → `possession`. Averting a feared future catastrophe → `security`. `not_stated`
only when the violator's aim is not shown. (B) `none` only for greed and cruelty; everything else → the
closest good, with a doubt.
**Recommendation: A** (cB-b01-adj, cB-b02-adj, cA-b01-adj, cA-b07-adj). Whatever the choice, the sheet's
sentinel line should read `claimed_good` (good id; `none`: … ; `not_stated`: the aim is not shown), to
match the format.

### MQ5. Made threats whose makers are only mentioned; buyers; a maker the work exempts (3 works)

**Question.** §3 MV wants "a named, shown violator"; K6 and §6.2 make "its makers" the violators of a
made threat. Do makers only mentioned in dialogue count? Do buyers? Does a co-maker the work presents as
a researcher whose work was hijacked count?

- *The Accidental Spy*: an unnamed American biochemist made the weapon, "interested buyers" bid for it,
  and the villain Zen enslaves a man to get it. The makers never appear.
- *Superman: Doomsday*: the creature's "creators" are only mentioned. A mining dig by Luthor's company
  frees it, and it kills Superman.
- *The Lottery*: Kessler co-made the sterility virus, but the work presents his research as stolen and
  weaponised by others. One analyst left him out of the violators.

**Options.** (A) Mentioned makers are violators. Buyers and holders only when they use the threat or
harm someone named. A co-maker the work exempts is left out, with a doubt. (B) Only makers the story
names and shows. Otherwise the shown releaser, when the release is reckless and weighed. Otherwise NV
(`source: unknown`). (C) A threat whose makers are never shown is NV.
**Recommendation: A.** The made-threat rule exists so that a made catastrophe is never NV. §3's "named,
shown" targets one-line misdeeds, not the makers of the plot's central threat. With clarification 5, the
outcome is then `defeated` when the threat is stopped.

### MQ6. B1 or B3 when a counted many faces a group set apart (3 works)

**Question.** M7 asks whether circles or a count decide; §6.3's A1/B3 and institution rows send
"not yet" and "many others at risk" to B3. Which governs when both fit?

- *Degrassi* "Fight for Your Right": Emma protests GM food in the cafeteria because "we don't know if
  it's safe". Ellie answers that "if I was starving in the third world" she would want it.
- *Painkiller Jane*: a government team hunts and chips "Neuros", people with an inborn aberration, "for
  everyone's safety". The work frames this as persecution of difference ("Is being different such a
  crime?").
- *Mouse*: after a killer with the "psychopath gene" is exposed, a bill to abort carrier fetuses passes
  by referendum. No one calls the selection wrong in itself, so MT-A1 fails its threshold.

**Options.** (A) The §6.3 rows override M5–M7 when they match. (B) What the work dwells on: a group set
apart by birth or kind → B1; the number at risk → B3; both weighed → two entries. (C) M7 first.
**Recommendation: B.** It mirrors the B / D row ("what the work dwells on"). With it, *Painkiller Jane*
stays B1, *Mouse* B3, and *Degrassi* turns on what the episode dwells on (the safety doubt: B3). Also say
that an MT-A1 that fails its threshold sends the coder on down the sub-key (cB-b08-c2).

### MQ7. Directions for non-genetic science and for IVF (3 works)

**Question.** Appendix A's row "a maker's, scientist's or institution's acts that make, alter or study
beings, also by a method that is not genetic" was used to point acts that are not genetic and not on the
genetic thread.

- *Neon City*: Xander's laser experiments wrecked the ozone layer, and the mutations followed. The facts
  code the experiment as `modify` (mutagenesis). One analyst gave `0`, the other `1` and condemned it.
- *The Lottery*: after a made virus sterilises humanity, a scientist fertilises the last eggs by IVF and
  the state seizes the embryos. Analysts pointed the IVF and the seizure `1`, `-1` or `0`. Ruling 3
  already puts the seizure off the thread (`0`, D5b), but not the IVF.
- *Mouse*: the neurosurgeon Han transplants Yo-han's brain into Ba-reum, the son of his blood. By the
  appendix row this neurosurgery points `1` in a work about a gene.

**Options.** (A) The appendix row covers only the making of beings on the genetic thread (assembling a
creature, as in *Flesh for Frankenstein*). Other science points `0` unless the facts code a genetic act
on the thread. Ordinary IVF, with no selection or alteration, points `0`. (B) Follow the fact coding:
every act it codes as genetic points, IVF included.
**Recommendation: A.** It agrees with ruling 3 ("ordinary IVF embryos … makes no being") and keeps a
laser accident or a brain operation from weighing on the portrayal of genetics.

### MQ8. An `argue` that uses a heredity or identity claim against a practice (3 works)

**Question.** D3 gives `0` to ideas of identity or of heredity against upbringing, and `-1` to arguments
that a practice should stop or cannot work. Which wins when one line does both?

- *Dobie Gillis*, act 13: Zelda concludes that heredity "isn't foolproof" and so drops her plan to choose
  a husband for his genes.
- *Molly*, acts 7–8: Buck accuses the doctors: "You made her into a person." This is an identity claim,
  and also a blame of the therapy.
- *Mouse*, act 27: a mother tells the geneticist whose fetal test branded her son "You were wrong,
  doctor."

**Options.** (A) `-1` when the argument's point is to stop, limit or refute a genetic practice (a
selection, a test, a therapy), whatever its content; `0` only when it only states what makes us or who
someone is. (B) `0` whenever the content is a heredity or identity idea.
**Recommendation: A.** The direction asks which way the element points at the practice, and these lines
point against it.

### MQ9. Judging a protagonist: as a person, or by their part on the genetic thread? (3 works)

**Question.** The minimum set makes analysts judge every protagonist. When the work's view of the person
has nothing to do with genetics, should they be `endorsed` (the work favours them) or `unmarked`?

- *Clone High*: the sympathetic clone teenagers (Abe, Joan, Gandhi) are the sitcom's leads. One analyst
  gave them `endorsed`, the other `unmarked`.
- *Degrassi*: Emma, the heroine, is endorsed as a person while her GM-food flyers are contested. One
  analyst split her person from her speech.
- *Mouse*: protagonists' killings with no entry were given `unmarked` by one analyst; the other asked
  whether to condemn them.

**Options.** (A) How the work presents the person as a whole (§6's "presents it favourably"),
practitioners being judged by their genetic work (appendix B). (B) Only their part on the genetic
thread; else `unmarked`.
**Recommendation: A.** It is what §6 says. Non-practitioners get no direction, so the count does not
move; only `framing` and fates read it.

### MQ10. A vice for killing as a means (3 works)

**Question.** Welfare's vices (greed, cruelty, recklessness, neglect) have no value for killing or
harming someone as a means to an end, which the MV-welfare forms list ("killing an obstacle").

- *The Twilight Zone* "8": the octopus kills the crew one by one to carry out its plan; coded `cruelty`.
- *The Lottery*: Darius murders Brooke, who claims back the embryo made from her egg; coded `cruelty`
  (sheet A).
- *Mommy's Little Princess*: Lizzy threatens and poisons rivals to win the princess role; `cruelty` was
  guessed.

**Options.** (A) Add `ruthlessness` (harm done as a means to one's end, regardless of the victim) to
welfare's vices. (B) `not_stated`, with a doubt (clarification 11). (C) Read `cruelty` broadly.
**Recommendation: A.** The form is common in these plots, and (C) blurs a vice the creators' view weighs.

### MQ11. What grants a side (K5)? (2 works)

**Question.** Does a grant need the side's own arguer, the same means, or a stated reason?

- *The Night They Took Miss Beautiful*: the agency plans to strike the hijackers, hostages and all,
  to destroy a weapon virus. The protagonist condemns this "preventive murder". Fabiani, a sympathetic
  minor character, destroys the virus himself at the cost of his life. Sheet B's analysts read this as
  granting the many's side (MT-B3); sheet A's adjudicator held that a different means grants nothing
  (MV-welfare).
- *The Lottery*: the state keeps the last embryos for the nation, and Brooke, whose egg made one, wants
  it back. James, who is not condemned, refuses to steal it and is furious at the theft, but gives no
  reason. One analyst read a grant (MT-D1), the other none (MV-belonging).

**Options.** (A) Anyone the work does not condemn, acting for the same good by any means, provided the
scene shows that good as the reason. A refusal or anger with no reason grants nothing. (B) Only an act
that serves the side as the conflict poses it (the same people sacrificed). (C) Any sympathetic reaction
grants.
**Recommendation: A.** It gives MT-B3 in *Miss Beautiful* (Fabiani dies for the many's safety) and
MV-belonging in *Lottery*.

### MQ12. `mode`: when is an entry a dilemma? (2 works)

**Question.** "First that fits" makes any bearer of both poles who hesitates turn an opposition into a
`dilemma`. `dilemma` feeds `scientist_ethics` (conflicted).

- *Painkiller Jane*: the team leader orders the chipping but spares one Neuro, and a technician argues
  for chipping and then frees a Neuro, while other characters bear each pole. Sheet A's analysts split
  `opposition` against `dilemma`.
- *Dobie Gillis*: the professor confesses, after the rigged race, his failing as a scientist. One
  analyst read this as a dilemma, the other as `implicit`.

**Options.** (A) As written: any bearer on both poles with hesitation → `dilemma`. (B) `dilemma` only
when the one who decides the conflict holds both poles and hesitates before acting; naming a loss after
acting is not bearing the pole; a minor bearer's wavering leaves an opposition.
**Recommendation: B.** It keeps `scientist_ethics` for scientists who are actually torn.

### MQ13. Is a claim that descent confers a rank an account (AC-H1)? (1 work, 5 agents)

**Question.** Should a claim that blood confers a title be coded as an account of what makes a person?

- *Mommy's Little Princess*: an ancestry test shows royal descent, and Lizzy insists that her blood
  makes her a princess. Her mother tells her she is "special because you're you", and the film refutes
  the title claim. Analysts coded nature against will, or nature against nurture, borne out `nurture` or
  `open`, or coded no entry.

**Options.** (A) AC-H1, pole 2 the closest force argued, `borne_out: open` unless the story shows a force
deciding. (B) Not an account: a claim about standing, to be weighed under §6.2 earned/given (MV-esteem)
when the work condemns it.
**Recommendation: B** (cA-b03-adj, cA-b03-c1). A title is not what makes the person, and AC-H1 feeds
`what_makes_us`.

### MQ14. A non-human that hijacks a human genetic programme (1 work, 4 agents)

**Question.** Which way does a non-human's genetic act point?

- *The Twilight Zone* "8": in an Antarctic station, Ling plans to use an octopus's genome to make a new
  human species. The octopus learns the code and "changes the sequence" so that her engineering will end
  humankind. Directions given: `0` (D2, no human agent) twice, `+1` (the practice in the antagonist's
  hands) twice.

**Options.** (A) `0`: D2's "change with no human agent". (B) `+1`: an engineering act aimed at an
outcome, with the practice in the antagonist's hands (*Hobbs & Shaw*). (C) `-1`: it defeats the humans'
programme.
**Recommendation: B.** D2 is meant for a natural or alien change that nobody designs; the octopus designs
one. Say so in D2: "a non-human who engineers a change on purpose is an agent of the practice".

### MQ15. A work with no genetic thread (1 work, 4 agents)

**Question.** What do the judgements hold when the facts have no actions and the conflicts no entries?

- *We Need to Talk About Kevin*: a mother recalls raising a son who commits a school massacre. Only a
  critic's "bad seed" line touches heredity, and the facts code no action. Analysts judged the mother and
  son from the relations, or judged nothing. The portrayal has no value for "no genetic content".

**Options.** (A) `judgements: []`, no fates; portrayal `neutral`; a doubt "no genetic thread: scope".
(B) As A, with portrayal `not_applicable` (as `intervention_outcome` already allows). (C) Judge the
minimum set anyway.
**Recommendation: B**, and the work goes back to Pass 0. The curator has already said *Kevin* leaves the
corpus unless nature and nurture are discussed.

### MQ16. AC `situation` is not recorded by sheet B (found while checking; 2 works with AC-G entries)

**Question.** The derivation of `identity_stance` (format D7) keeps only AC-G1 entries with `situation:
made` and AC-G2 entries with `situation: copy`. Sheet B's conflicts have no `situation` field, although
the WK/AC appendix describes the situations. So `identity_stance` is `unmarked` for every B work:
*Molly* ("You made her into a person" against "She was always a person") and *Superman: Doomsday*
(Luthor's clone, "a fake"). No agent raised it, because the judgements sheet was written for the
format-A input (clarification 1).

**Options.** (A) Add `other.situation` to AC-G1 (`made` · `lost`) and AC-G2 (`copy` · `changed`) in
conflicts §7 and the format. (B) Derive the situation from the facts (the being's `origin`: made → made
or copy; else lost or changed). (C) Drop the filter: every AC-G1 and AC-G2 entry counts.
**Recommendation: A.** The appendix already defines the values, and coders choose them as part of
reading the entry. `derive_common.py` must also read `pole_cites` and `cites`.

---

## Part 3. Editorial fixes not raised by agents (outside the triage)

1. `conflicts.md` §3, genetic thread: "The facts' wider thread is context Not either:" → "The facts'
   wider thread is context. Not either:".
2. `conflicts_format.md`: "(sheet §8)" (line 4) and "see sheet §8" (rows `answer`, `borne_out`) → "§7";
   sentinels and values are in sheet §7.
3. `judgements_format.md` §4 example: the scientist records lack `expertise` and `description`
   (clarification 4 gives the fix).

---

## Dropped (fails the triage rule)

- **Evidence lists and dossier quotes** that duplicate a fact's `evidence` (5 adjudicators). The
  adjudicators say these changed no value.
- **Mockery and comic register** (*Dobie*, *Clone High*). Raised often, but both sheets' analysts reached
  the same values.
- **A made pathogen with no genetic wording** (*Another World*, *Miss Beautiful*). Every analyst
  followed the facts' `origin: engineered`, so no value differed.
- **Freedom or dignity for a child bred as a project** (*Red Virgin*, sheet B): both analysts chose
  freedom. MV-welfare or MV-dignity for a maker killing a failed product: disputed only on sheet A.
- **MT-B3's many pole, welfare or security** (*Mouse*): both analysts followed §5 (welfare).
- **A pardon after a defeat** (*Mouse*): both analysts chose `defeated`.
- **One work, one agent:** `torn` with one hesitating violator among several; NV `lost` or
  `survived_at_cost`; NV source for a trait later traced to a maker; centrality of a one-scene claim the
  ending answers; AC-G1 from one accusation; AC-G2 or AC-H1 for a programmed clone; a mother killing her
  failed eugenic daughter (`1` from both analysts); a rigged demonstration (`-1`); exposing a finished
  programme (both `-1`); a cliffhanger fate; `intervention_outcome` per unit; `mixed` or `neutral` for
  a debate that declines a verdict; tags `pandemic` (mass poisoning), `evil_corporation`, `dystopia`,
  `courtroom`, `investigators`, `human_experimentation` (no B disagreement, or one agent).
- **Sheet A only:** the "48 tags" count; `main_aim` classes; AC-G1 `situation` values (but see MQ16);
  MT-A2 pole 1 `whose`; the portrayal reason's length.
- **Facts gaps** (missing participants and acts) go to the fact coders, not to sheet B.
