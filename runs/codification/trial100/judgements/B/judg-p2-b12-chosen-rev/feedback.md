# Feedback: judg-p2-b12-chosen-rev

## How often each rule changed something

| Rule | Changes | Works |
|---|---|---|
| 1, genetic cure as rescue | 0 | none |
| 2, which elements to judge | 7 elements dropped (with 7 directions): Addams 2 action 7 and WP; Dune actions 2 and 8 and LG; Seobok KO; Krispr KO | 4 of 5 |
| 3, who is a practitioner | 1 scientist record added: Save Sandra GM | 1 of 5 |

No portrayal or `intervention_outcome` changed. Every dropped element was `unmarked` with direction 0, so the count and the reading stay the same.

## Notes on applying the rules

- **Rule 1** came up twice and changed neither. In *Save Sandra*, the stem-cell therapy (8) was already `1`. In *The Addams Family 2*, Wednesday turning Fester back (19) stays `-1`. The work frames it as her renouncing the practice: "they don't need improving ... I'm the one who was looking for change". It sits on MT-A1's pole 1 ("people as they are"), and the means is the family's blood in a necklace (technique `unexplained`), not a genetic technique shown as the rescue. That fits the rule's renouncing clause exactly, so it was easy to apply here. A work where the maker undoes her work and the undoing also rescues the victim would be harder. The rule's two clauses can both apply, and the framing has to decide.
- **Rule 2** was mechanical for unmarked elements outside the minimum set and outside the entries. One case needed care. Unmarked elements that an AC entry cites in `pole_cites` (Addams WP, Seobok KO, Krispr KO) count as "cited by an entry" under J1, but AC carries nothing. So they fall to J6, and rule 2 drops them. I kept Seobok's relation `GH works_under AH` (unmarked), because MT entries carry it (a clash), and rule 2 keeps whatever the entries carry. I kept unmarked minimum-set actions (Sandra 1 and 9, Addams 15, Krispr 9). No required practitioner was missing in any work.
- **Rule 3**: the grandmother in *Save Sandra* "clearly argues for" removing the mutation by insemination, so she needed a record. I set `weighs_people_first` to `not_shown`: her motive is not stated, though the parents' reply ("quickly make another one!") could support `no`. Seobok's Gi-heon accepts the clinical trial as a patient ("Let me be a part of it"). I did not count him as a practitioner, because he is not coded as agent or instigator of a genetic act. The rule does not say whether a consenting patient "orders" his own treatment.

## A possibly wrong result

Rule 2 drops Dune's planting of the Lisan al-Gaib prophecy (2), which had direction `1` (keeping the programme going). The adjudicated value was `unmarked`, so the count does not change. Still, the act is one of the programme's main manipulations in the work. If later parts frame it, dropping it here loses it.

## Minutes per work

Save Sandra 8; The Addams Family 2 7; Dune 5; Seobok 6; Krispr 4. Setup and checks about 10.
