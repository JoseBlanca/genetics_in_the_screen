# Feedback (heroes-facts-C)

## (a) Rules that were unclear
1. **by_heredity for acts against people with abilities.** The rule counts "status" and "a designed nature" as heredity, but does not say whether an inborn power the series ties to genes counts when the episode itself never names genes. Passage: "Nathan's round-up of people with abilities runs through Volume Four [enrich_3]" against "Danko ... argues ... the people he hunts 'All inherited abilities from their parents'" [tt1054840]. I coded `yes` (doubt).
2. **S1 (b) with a non-product.** People with abilities are not genetic products (nothing made them), so (b) reaches them only through "another genetic_status and the dossier names it as a reason". Redemption episodes name the ability as the reason ("You're not normal.", tt1510014) but never as genetic. The rule does not say whether "status" must be named as genetic.
3. **What the topic of an argue about a person is.** Mohinder's "My father was Dr. Mengele?" (tt1054845) is about a person's practice; I made the practice the topic. A slot for an argue about a person (defending or accusing him) would help.
4. **Taking another's power** (Sylar, Samson: tt1054840, tt1054843): `use`, `damage` or `modify`? The series says Sylar "absorbs people's DNA" (tt1385195); I coded `modify` of the taker with the victim as `source`, and Samson's failed attempt as `use`.
5. **substitute and technique.** When an identity is occupied by a DNA-based shape-shifting (tt1394706), the sheet does not say whether `substitute` may carry a technique.

## (b) Values needed and missing
- `story_end` fate for a public coming-out (Claire, tt1582860): chose `freedom`.
- A purpose for an argue that only reflects or laments (Mohinder's "destined to repeat our parents' mistakes", Sylar's "I didn't want to become him"): used `not_stated`.
- `knowledge` vs `idea` for "abilities are genetic" when stated as fact by a character ("what I have is genetic", tt1054845): coded as an argue of the idea.

## (c) Where the sheet did not decide, ranked
1. Whether the many "setting only" acts of Volumes Four and Five (round-up, lynching, carnival recruiting) are on the genetic thread at all; this decides most of Fugitives and Redemption.
2. Whether Chandra's 1961 force (physical, per the enrichment) and the film that carries it are on the thread; it is the hinge between Coyote Sands and Redemption.
3. How to code the massacre at Coyote Sands, where the sources split between Alice's storm causing a riot and the guards opening fire.
4. Chandra's narrative_role and the purpose of his injections (not stated in the sources).
5. One idea or several for "children repeat their parents" across Sylar, Mohinder and the narration.

## (e) Minutes
About 15 minutes of wall-clock time (11:27 to 11:42 by the shell clock).
