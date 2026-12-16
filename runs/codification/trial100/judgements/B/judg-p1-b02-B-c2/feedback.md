# Feedback, judg-p1-b02-B-c2

## (a) The sheet: unclear, missing, or forced choices

- **§2 J2 / §4, a protagonist who bears different poles in two entries** (*Molly*: Buck in MT-A1 pole 1 and MT-C1 pole 1; *Degrassi*: Emma in MT-B3 and MT-D1). The sheet makes it a clash, judged. It does not say how to value a person whose *speech* is contested but whose *standing* is endorsed. I split it: Emma endorsed, her flyers (act 6) and the idea ID contested. Two coders can split this differently; a rule such as "the person takes the protagonist's value, the act and the idea take the issue's" would help. The same clash arises for the relation `BU genetic_sibling_of MO` (cited by both poles), which feels odd to judge at all.
- **§2 J4, redeemed violators** (*Superman: Doomsday*, the clone CL). The entry says `defeated`, but the work endorses his later acts (freeing himself, destroying the facility, "Protect the people"). The sheet says not pre-filled, "usually with a change", but not which starting value to record. I used `condemned` (over the entry's acts 12 and 18) and one change to `endorsed` after 18. The `after` convention (last action before the change) is awkward when the entry's own act 18 comes after the acts that earn the redemption (13, 16).
- **§4 note on MV `other.cited.violation`** (*The Accidental Spy*: KX, KC; *Neon City*: KS, KD, EUG in cites; *Doomsday*: relations and KS, KA in cites). The sheet says these are not carried and to "judge from the facts", but not whether they must be judged. I judged EUG (central practice) and left the rest unjudged. A line "judge only if the minimum set or §9 asks" would settle it.
- **§6 minimum set, "harm outcome for another participant"**: the clause is mechanical, but several acts that matter have an empty outcome list (*Neon City* act 12, Stark's revenge, harm to Jenkins not coded; *Spy* act 10). I judged act 12 anyway; unclear whether to flag it `minimum_set: yes`. I flagged by the literal rule only.
- **§9 D2/D5, acts by a pathogen's buyers or by a released product's victims**: Zen buying the weapon (*Spy* act 9) fell between D5 (programme) and D6 (another end: enslaving Yong). I gave 1; 0 is arguable. Similarly *Doomsday* act 2 (LexCorp frees Doomsday while mining): I gave 0, but the appendix line on "the making behind a world wrecked by an experiment" would send the maker, not the digger, to 1.
- **§9, D3 for an `argue` that is about personhood and also about the therapy** (*Molly* acts 7, 8): I gave 0 (identity), but Buck's charge is also a blame of the therapy; the sheet's "hesitation points as an argue against" could give -1.
- **§9, kinship acceptance** (*Molly* act 9: Buck accepts Molly as she is, endorsed by MT-A1): D2 says kinship acts 0, but the MT-A1 pole is exactly "accept rather than re-engineer". I gave 0; the endorsed `-1` reading is plausible.
- **§7 fates**: when a victim has also done harm (the clone CL; Emma suspended after a food fight she triggered), `earned` and `just` are hard to set; "unmarked" is the escape but is vague. I put CL earned yes (own killings, then atoning plea), just unmarked.
- **§10 `intervention_outcome`** (*Degrassi*): the facts code no outcome for any act, only argued risks; I chose neutral, though the portrayal is mixed. The sheet says "weigh as the work does"; with only argued outcomes it is unclear whether to count them.
- **`weighs_people_first`** has no rule for a scientist who gets consent and states risks but argues for a second attempt for knowledge's sake (*Molly*, Brookes: I chose `yes`, a close call), or a maker whose regret is stated but not coded as an act (*Doomsday* DC: `no`, `turn_after: none`).
- **Whether non-genetic "science" is genetic** (*Neon City* act 1, Xander's laser experiments coded as modify/mutagenesis): the sheet's "no listed value fits" rule helps little; I judged and directed it (condemned, 1) and put the doubt.

## (b) Scientist descriptions

- Three to six sentences fit when the enrichment has a dedicated paragraph: Xander (*Neon City*), Brookes (*Molly*), Luthor (*Doomsday*) all fit comfortably.
- Too thin for a full description: the unnamed biochemist AB (*Spy*; I wrote four sentences, all from one dialogue passage), the creators DC and the corporation LC (*Doomsday*; three sentences each, mostly saying what is not shown), and the team HO (*Molly*; two sentences, one saying the film gives them no presentation). For an organisation or group (LC, HO) "how the work presents them as a person" has no meaning; the sheet could allow a shorter or `not_applicable` description for a group.
- Scientists with no genetic work (*Spy* SC; *Doomsday* RB): `not_applicable`, `not_shown`.

## (c) Facts and conflicts: what was missing

- *Neon City*: no entry for Xander's act 1 (the conflict file doubts it); the film's cause of the mutations is thus unjudged by any entry. Fine for the portrayal here, but the facts do not say whether act 1 is genetic at all.
- *The Accidental Spy*: the facts' minimum-set rule makes act 13 (Zen's accidental death, agent none) a required element; `agents: ["none"]`. I judged it unmarked, direction 0. The MV entry's violators (AB, BY) are mentioned only in dialogue; Zen has no entry (adjudicated away), so his judgement and fate rest on my reading.
- *Degrassi*: MT-D1's pole 1 cites the relation `SN rearing_parent_of EM` for Snake's "as your teacher... you're stuck" line, but Snake has no act of his own coded; the relation is carried contested only.
- *Doomsday*: no entry for the clone's redemption (outcome `defeated` in MV-welfare); no entry for acts 13, 16, 17 (the clone freeing himself and destroying the programme), so their `endorsed` rests on my reading. Act 5 (Superman against Doomsday) also has no entry, and Doomsday has no MV or NV (the entries doubt NV).
- Fact coding of *Molly* act 4 (Buck's refusal of the second graft) as `care` with `success: stopped` fits the key but makes Buck an agent of a genetic act, which the sheet's practitioner rule then has to excuse.

## (d) Minutes per work

Rough, including reading: *Neon City* 14; *Molly* 14; *The Accidental Spy* 12; *Degrassi* 10; *Superman: Doomsday* 20; reading the sheets and building the helper script about 15 more (not counted per work).
