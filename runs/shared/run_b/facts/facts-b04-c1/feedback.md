# Feedback, facts-b04-c1

Work: tt0112173, Space: Above and Beyond.

## (a) Rules that were unclear

- **Discrimination by origin as a genetic act (§5.4, §5.5).** "Any act `by_heredity: yes`" is genetic, so a lynching attempt ("a group of natural-born men hunt Cooper Hawkes, an In Vitro, and try to lynch him"), a Senate quota and a documentary all become `genetic`, technique `none`. The validator then asks for `practice_status`, which has no meaning for a lynching; I wrote `not_stated` (actions 8, 9, 20, 22, 46).
- **Killing the unborn in artificial wombs (A1 against A3).** "168 In Vitroes, the most power for the fewest lives". A1 (`prevent`) comes first in the key, but "a killing is always `damage`". Coded `prevent`, patients `affected` (actions 16, 18).
- **Conditioning a mind to serve another (A3 against A5).** "conditioned during his loyalty test to kill at the sight of Chaput's party emblem": A3 `damage` comes first, `use` describes it better. Coded `use` (action 23).
- **Unstated human agent.** With agents `not_stated`, the validator warns that `practice_status` should be `not_applicable`, yet the agents are plainly human (actions 23, 41). I kept `not_stated`; the two warnings remain.
- **A conditioned person who resists (§5.3).** "Hawkes fights the compulsion": `instinctive` leaves no slot for the resistance (action 24).
- **`mention` fields inside a coded unit.** Are emergency acts of a `mention` field coded when they precede the main act (West's wounds, "Stay with the Dead")? I left them out.

## (b) Values needed and not in the lists

- `purpose`: making someone fit for duty again at the cost of health (McQueen's implant, "The Angriest Angel"). `heal` used; proposed `restore_fitness`.
- `technique_mind`: conditioning (Hawkes, "Eyes"). `other` used.
- `technique_care`: withdrawal or detoxification ("R & R"). `other` used.

## (c) Places where the sheet did not decide, ranked

1. `prevent` or `damage` for the unborn of Section 46 ("Mutiny").
2. Whether social discrimination against a made people is `genetic` through `by_heredity`.
3. `use` or `damage`, and the agent, for the conditioning of Hawkes ("Eyes").
4. Whether the loyalty test belongs to the genetic thread or to the mind field ("Eyes"). Coded genetic, in the arc.
5. `genetic_status` of an engineered people with no designed trait named: `lineage` used.
6. Realism of psychic testing: the act is real, its object supernatural ("Level of Necessity").

## (d) Units too thin to code

None. The thinnest are "R & R" (3 actions) and "The Angriest Angel" (5): no dialogue file for either, so consent, foresight and the doctors' motives are mostly `not_stated`.
In the arc, "Dear Earth" has no act of making or testing In Vitroes; only the documentary was coded.

## (e) Minutes per work

- tt0112173: about 6 minutes.
