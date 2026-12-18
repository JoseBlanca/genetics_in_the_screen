# Feedback, fact-p2-b19-c1

Work: tt0813715 *Heroes*, coded in six arc units from the enrichment's table: Chandra's list, Shanti virus, The formula, Coyote Sands, Fugitives, Redemption. 91 actions and 68 participants. The validator reports 0 errors and 0 warnings.

## (a) Unclear rules

1. **`order` across units (§2 "in units", G6).** "`order` runs on across units" and "actions in the order they happen in the story" conflict in a series with six arcs, flashbacks (1961, 1977, 1991) and time travel. I numbered unit by unit, with story-world order inside each unit. For example, Coyote Sands 1961 (C1–C4) comes after the 2008 formula actions.
2. **Ability absorption (S1, A2).** Bennet: "I think the infusion of so many alterations to your DNA has corrupted your mind". Sylar: "I seem to be able to absorb people's DNA." A killing that also changes the killer's genome, as the work frames it, has no act or technique. I coded it as `damage`, with Sylar as an affected patient (body: benefit). The DNA from the toothbrush I coded as a genetic `use`.
3. **Blood used for an inborn property (§5.4 "blood only when taken for its genes").** Claire's regenerative blood is used as a cure and transfused into Bennet. It is taken because of her inherited ability, not for its genes. I coded the taking as `use`, `by_heredity: yes`, technique `none`, and the transfusion as `care`, `biologic`.
4. **Future timelines that are later averted (S1E20, S2E7, S3E4).** The sheet does not say whether acts in a visited future are story-world events. I coded the S1E20 future (breeding outlawed, the fake "treatment") and left out the 93%-pandemic future and the synthetics' war.
5. **Modify versus create for infants "created" (F1).** Zimmerman: "I created you."; Angela: abilities "used on a number of infants". It is unclear whether the triplets were made or changed. I coded `modify`.

## (b) Values missing from the lists

- technique: `absorption` (proposed in the file).
- act: none was missing, but "occupying someone's identity from their DNA" (Sylar as Nathan) splits awkwardly between `use` (the DNA) and `substitute`.
- affiliation: nothing fits a secret organisation behind a paper-company front (the Company). I used `unknown`.

## (c) Places the sheet did not decide, ranked

1. Order numbering across units in a long series (above).
2. Whether a series whose genetics is a premise (people with abilities) puts every act done because of an ability on the thread under S1(b). Followed literally, it pulls in most of the plot. I kept to acts where the ability or the genetic framing is the stated reason.
3. The action target for long arcs: the virus and formula arcs ran to 22–23 actions, even after merging.
4. Averted futures (above).
5. `access` for a world where the interventions reach only captives and infants (`imposed` or `not_applicable`).

## (d) Units too thin to code

- **Redemption (Volume Five, S4E1–S4E18):** genetics is the setting only (enrichment: "none carries a genetic act"). I coded five actions on Samuel's use of people with abilities and Claire's public reveal. A stricter reading would drop the unit.
- **Coyote Sands:** S4E9–S4E10 add only Chandra's physical "force", which is not genetics. The unit rests on S3E22–S3E23.

## (e) Minutes

tt0813715 *Heroes*: about 35 minutes (reading about 60 episode dossiers by section, then coding).
