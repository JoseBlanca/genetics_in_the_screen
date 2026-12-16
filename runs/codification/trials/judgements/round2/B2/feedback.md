# Coder B2: feedback on judgements sheet B (round 2)

Works coded: 12 (Okja, Code of a Killer, Never Let Me Go, Annihilation, Forbidden World, Orbiter 9,
The Lost World, Lilo & Stitch, Creator, One Piece (2 arcs), Looking for Eternity, The Terror Beneath).

## 1. MT `open` / `compromise` carries `contested` to people the work clearly endorses (§4, §5)

The biggest source of overrides. §4 puts every bearer, act and cited element of both poles at
`contested` when the answer is `open` or `compromise`. In practice the heroes often sit on one pole:
- *Lilo & Stitch*, MT-B3 `compromise`: Lilo, Nani, the adoption (7), Stitch's ohana plea (16), the idea
  IO and the relation "LI rearing_parent_of ST" all come out `contested`. I overrode seven elements.
  The compromise is about where Stitch serves his exile, not about Lilo's side.
- *Okja*, MT-C1 `open`: Mija, her wish (KM), the knowledge of the abuse (KT) and the exposure itself
  (11) all come out `contested`. Four overrides.
The §5 case list has no row for "a bearer of one pole whom the work clearly endorses" or "a pole
element the tension does not question" (the tension is over the means, 6, not over the exposure, 11).
I used the general "clearly departs" test, but a coder who reads the §5 table as closed would leave
these `contested`, so this will be a reliability gap. Suggest: a §5 row for protagonists and
for acts or ideas whose value the tension does not put in question; or have the conflict coder mark
which pole elements are actually disputed.

## 2. A pole's `other.cited` can carry the opposite of what the work says (§4)

*Creator*, MT-A1 `pole_1`: the cloning project PR is cited on pole 1 (accepting the death), because
pole 1's acts halt it. §4 carries `endorsed` to PR, i.e. the project the work has the hero give up.
I overrode to `condemned`. The carry rule assumes a cited element *is* the pole's good; sometimes it is
the *object* the pole acts against. Same risk in *Okja* (KT cited on the exposure pole). Suggest:
cited elements carry only when they are the pole's good or idea, not its topic or target.

## 3. J4 trigger "the work endorses other acts of theirs" is too broad

*One Piece*, Judge: four defeated MVs, no regret, but the work endorses one late act (repaying a debt,
19). Read literally, J4 sends him to judgement. I judged him `condemned` anyway; the source changes
from `carried` to `judged` with no change of value. Suggest: J4 applies only when the endorsed act
changes the reading of the violator (repentance, redemption), not for one honourable beat.

## 4. Natural or alien harms: `condemned` or `unmarked`? (§4 NV row, §6)

§4 says NV carries nothing, "judge the acts against a natural threat", but not what to give the
harming acts themselves (*Annihilation*: the Shimmer's mutations, the bear's kills). I used
`unmarked` for every act with no will behind it and `condemned` only for the Shimmer as a participant.
The same question comes up for animal acts in *The Lost World* (the T. rexes kill Eddie, Burke,
Ludlow). Their directions are 0, so the portrayal does not change, but the other coder may differ.
A one-line rule would fix it.

## 5. `intervention_outcome` with no human practice

*Annihilation*: the only genetic actions are alien refractions. The §10 rule counts "the outcomes of
the genetic actions", so it gives `negative`, while my `analyst_reading` is `neutral` (no human
genetics). Suggest: changes with no human agent (D2 cases) do not count, or `neutral` for them.
*The Lost World*: the rule excludes harms laid at others (Ludlow), which leaves almost nothing but a
backstory making; I chose `mixed` and was unsure.

## 6. Directions I was unsure of (§9)

- D2 "a test used only to identify" against D7 "the knowledge gained": *Code of a Killer*. I gave the
  lab discovery of DNA fingerprinting (2, KF) `1` and its forensic use (3, 4, PD) `0`. With all at 0
  the work comes out neutral; with 2 at 1 it comes out positive. This one choice decides the portrayal.
  Suggest: say explicitly whether discovering a forensic method counts as genetics.
- D2 "therapy with a drug" against D5 "reversing an alteration": *One Piece*, Sora's counter-drug to
  undo the genetic surgery (8). D2 comes first and says 0; the §9 question says -1. I gave -1.
- Containment of a dangerous made being by its maker or the authorities (*Lilo & Stitch* 3, 5, 13–15):
  D5 "ending a threat that comes from its making" (-1) against D6 "acts on a made being for what it is"
  (0). I gave -1. With Gantu's capture condemned and -1, it counts *for* genetics, which feels odd.
- Lies or acts that serve an anti-programme mission (*Okja*, K's mistranslation, 5): -1 by aim, but
  the object is Mija's will. I gave 0.
- Institutions that both serve and reform a programme (*Never Let Me Go*: Miss Emily and Madame). I
  split them 1 and -1 by their main acts; one direction per participant cannot hold both.
- A practitioner who changes (SI in *Orbiter 9*, Vegapunk, Jumba): the direction is single and the
  script reads the starting value, so a redeemed maker counts only as condemned or contested.

## 7. Smaller points

- §7 `turn_after` must be "their act of repentance", but often the repentance is not coded as the
  violator's own act (Vegapunk's secret gift of command, K's confession in *Okja*). I used the nearest
  coded act or `development` in `changes`; a rule for that would help.
- §8 `after` "the order of the last action before it": when the turning act is the participant's own
  coded act (Roland declines, 13), it is unclear whether `after` is 12 or 13.
- §5 temptation reading (*Creator*): the §5 override for a losing pole's act needs "it shows the act
  bringing the harm"; the §6 temptation reading condemns the renounced genetic act without harm. When
  the act is carried, it is unclear whether the §6 reading may justify the override. I used it.
- §5 "bearer of both poles endorsed, cost shown": in *Creator* the cost is not shown (`remainder: no`),
  so Harry stays `contested` although the temptation reading says the renouncer may be endorsed.
- Clash (*Looking for Eternity*): Antoine gets `contested` from the open MT-C1 and `condemned` from
  MV-knowledge. Fine, but the sheet gives no hint for weighing a clash.
- Units: the fact coding gives participants no unit, so which arc a participant is "in" (and needs
  judging in) is the coder's guess (*One Piece*: Luffy, the Straw Hats, the practice PL).
- `notes.md` is cited by the sheet and format (§4 note, D1 readings) but was outside my allowed
  reading list, so I could not use it.
- `scientists`: "the script rates only those who do genetic work, the rest are not_applicable", but
  the format offers no `not_applicable` value; I used `not_shown` for non-genetic scientists.

## 8. Length and use

The core sheet (254 lines) plus the format (200) and the appendix (73) is long but workable; §2's key
and the §4 table were the parts I used most, the §9 key and appendix next. The appendix overlaps §9
heavily: the near misses in §9 and appendix C could be merged. Coding took about 1.5–2 times longer for
works with MT entries than with MV-only ones, mostly because of the overrides in point 1. The
validator checks in the format (refs, carried values, minimum set, directions) were easy to script
and caught nothing after I wrote my helper, which suggests they are clear.
