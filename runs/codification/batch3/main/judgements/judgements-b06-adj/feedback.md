# Feedback, judgements-b06-adj

The two analysts agree on every element value, direction, `fate_earned`, `fate_just`, change,
`intervention_outcome` and `portrayal` that both recorded. Of the 32 records, 11 choose between two
descriptions.

## Disagreements that recur

| Disagreement | Cases | Cause in the sheet |
|---|---|---|
| `entries` of a fate | 7 (*Carnosaur* DO, TH, JP; *Beavis* BE, BU; *The Patriot* TOWN, JUDGE) | §7 asks for every entry "which bears on this ending" and does not say how near the link must be. |
| an element outside the minimum set listed by one analyst | 5 (*Carnosaur* 17, 26, ID3; *The Double* 11; *The Patriot* ANN), 4 with a direction | §6 "Also judged": "only when the work clearly endorses or condemns it" leaves open the villain's plea, a villain's further act beside others already carried, and the hero's helper. |
| `minimum_set` on a supporting or minor participant | 2 (*The Patriot* GOV, SCI) | A slip: §6 is clear. |
| who is a practitioner | 1 (*The Patriot* BACH), which moves a direction and a scientist row | §9 lists who carries out, orders, pays for or argues for an intervention, and does not mention an official who keeps a stock of a made germ. |
| `weighs_people_first` of off-screen makers | 1 (*The Patriot* SCI) | §10: "a coded act of theirs that harms or overrides people" against "silence". Making a weapon that others release fits neither plainly. |

## Changes that would prevent them

1. **§7, `entries`**: "Name the entry of the ending act, and any other whose acts lead to it through
   `caused_by`; not a harm the participant survived or that plays no part in the ending. For a
   rescue or a reward, name the entries whose harm it undoes." (The test I used.)
2. **§6, "Also judged"**: add that an `argue` made only by a condemned figure for their wrong, and
   the idea it voices, are listed as `condemned`; and say whether further acts of a carried violator
   or hero are listed when the entries do not cite them. I kept them when the evidence was plain.
3. **§6 or `codify.py check`**: compute `minimum_set` for participants from `narrative_role`.
4. **§9**: add the keeper of a stock or programme who neither ordered nor pays for it. I read this
   case as not a practitioner.
5. **§10, `weighs_people_first`**: say whether making a weapon, with no person harmed by the act
   itself, is `no` or `not_shown`. I chose `not_shown`.
6. **§10, `description`**: say whether reviewers' labels ("mad doctor", "sellout") may be quoted. §0
   bars critics' readings as evidence, while the enrichment offers them. I left them
   out; three kept texts still cite a review for a plot fact.

## For the curator

- *The Patriot*, WES: a maker by the fact coding (action 1), kept `endorsed` with direction `-1`, as
  both analysts have him. No source says that NAM-37 is his. By §6 a maker whose work brings the
  harm is never `endorsed`; if the coding of action 1 stands, `contested` is the alternative.
- *The Double*: `mixed` depends on reading the conservation of species (1) and the handing on of the
  science (16) as genetics.
- *Beavis and Butt-Head Do America* and *The Patriot*: no source says that the virus was genetically
  engineered. Both `negative` portrayals follow the fact coding on this.

## Minutes per work

About 1 per work: some 6 minutes for the five, with the reading, by the clock of the scratch files.
They were read together, so I have no separate time for each.
