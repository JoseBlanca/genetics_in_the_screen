# batch2-b05 feedback

## How often each rule changed something

| Rule | Changes | Where |
|---|---|---|
| 0 (stale doubts) | 4 | Gargoyles 2 (the act 27 and act 28 doubt lines), V 2 (LP/VD line corrected; RY/AM/QE line dropped) |
| 1 (main act judged; contested kept) | 12 | Gargoyles 7 (27, 28, AN and ID1 restored as contested, plus 3 directions); Painkiller Jane 5 (act 21 added `unmarked` and act 35 added `endorsed`, each with a direction; one Bolnar doubt corrected) |
| 2 (going back to the natural way is not a cure) | 0 | No act in these four works returns reproduction or a population to its natural course. Restored act 28 (Gargoyles) points `1` as an argue for a genetic cure of a living being; it is recorded under rule 1 |
| 3 (ordinary IVF) | 12 | The Lottery only: facts 6 and 32 set to `not_applicable`; their directions changed to 0; AL's and JL's direction reasons changed (they stay practitioners through the DNA tests 16 and 17); DOH's direction dropped and its scientists record set to `not_applicable`; 2 doubts; portrayal reason (value `mixed` kept) |

No portrayal or `intervention_outcome` value changed. Only the Lottery's portrayal reason changed.

## Tags: 19 settled

- **Rule kept, 7:** nature_nurture (Gargoyles, PJ), dna_identification (Gargoyles, V), eugenics `no` (Lottery), genetic_discrimination and gene_therapy (V).
- **Rule overruled, 12:**
  - mutants ×2: Gargoyles' Mutates and PJ's Neuros. The work calls them mutations, but the facts code no mutagenesis act.
  - hereditary_disease ×3: PJ, Lottery and V. The rule picked up a `disease` trait or a single screening line.
  - predictive_testing and gene_therapy in PJ.
  - genetic_discrimination in Gargoyles.
  - genetic_engineering and dystopia in the Lottery.
  - engineered_pathogens and evolution in V.
- **Hand majority overruled, 7:**
  - nature_nurture: Gargoyles and PJ, 4 of 4 hand taggers said no in PJ.
  - dna_identification: Gargoyles and V.
  - genetic_discrimination and gene_therapy in V.
  - eugenics in the Lottery, where 3 of 4 hand taggers said yes.
- **Hand tie, decided myself, 1:** PJ hereditary_disease (2–2), decided `no`.

## Hard to apply

- **Rule 1, "main genetic act":** When an episode's genetic act is a test and the plot turns on what the test enables, it is unclear which act is the main one. In "The Amazing Howie" the test is act 21 and the chip it leads to is act 25. 25 was already judged; I also added 21 as `unmarked`. "Beast of Bolnar" had no genetic act judged at all.
- **Restoring dropped contested elements:** The `revision` record keeps only the value, not the reason or evidence, so I had to rebuild both from the dossier. Rule 2 also sits uneasily on restored act 28. Its original `-1` ("undoing the alteration") contradicts the earlier revision's genetic-cure `1` for acts 6, 25 and PC, so I gave 28 `1`.
- **Rule 3 in the Lottery:** Alison and James stay practitioners only because they read a virus husk in donors' DNA (16, 17). It is a judgement call whether that counts as "testing someone's genes to diagnose".
- **Tags:**
  - `eugenic_enhancement` is in the sheet but not in the hand-coded tag set for PJ and the Lottery, so I did not code it. PJ would be `yes`: Roberts says he works on "improving the species".
  - `mutants` against `genetic_engineering`: Gargoyles' Mutates are designed by splicing, yet made with "a mutagenic formula".
  - `predictive_testing` against `dna_identification`: DNA tests that classify someone's present status, like PJ's "Neuro positive".
  - `gene_therapy` against `human_enhancement`: V's DNA injection both saves dying boys and completes a breeding plan.

## Minutes per work

Gargoyles about 25, Painkiller Jane about 15, The Lottery about 15, V about 10.
