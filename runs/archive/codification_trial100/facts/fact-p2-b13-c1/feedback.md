# Feedback: fact-p2-b13-c1

## (a) Rules that were unclear
- **Accidents with no named operator** (Twovix, tt17079354): "An orchid carried in a crate gets into the transporter and Dr. T'Ana and the engineer Billups are merged". The sheet says an accident is "an intentional act with an unforeseen outcome", but here nobody is said to have run the transport. I coded agent `none` (as for lightning). The same happens in TMNT (tt8589698), where "the ooze falls into the water" when the machine is destroyed.
- **Species from outside knowledge** (Twovix): the dossier gives no species for T'Ana, Tuvix, Freeman and so on. G4 forbids filling them in from general knowledge, so `kind` is `not_stated`. Coders who know Star Trek will differ here.
- **Origin of beings changed after birth** (TMNT): Superfly was mutated on purpose and the Turtles by accident, by the same ooze. `origin` could be `engineered` for him and `natural` for them. I coded all of them `natural` + `trait_variant`/`induced`. The sheet does not say whether `origin` means how a being came to exist or how it came to be what it is.
- **`stance` on a `reveal` whose topic is knowledge but which also voices an idea** (Playdate, tt31425731): Kurtz's "All we needed was your superior DNA" is testimony and a hereditarian claim in one. I coded `reveal` of the knowledge, `stance` `not_applicable`.
- **Separating a merged being** (Twovix): the act is `modify` (the genome changes) and also, as the work frames it, a killing ("A killing is always `damage`"). The order of the key (A2 before A3) decided it, but the rule on killings seems to say otherwise.

## (b) Values needed and missing
- technique `fusion` and origin `fused`: whole beings merged into one and split back (Twovix). Proposals are in the file.
- `genetic_status` has nothing for a fused or chimeric being (T'Illups is coded `none`).

## (c) Where the sheet did not decide, ranked
1. Whether a story with no named operator of the accident has agent `none` or `not_stated` (Twovix, TMNT).
2. `borne_out` for an idea the comedy sidesteps (Twovix: the "is the merged being a person?" dilemma, coded `open`). The same question came up for opposite hereditarian claims about one boy (Playdate: "not in his DNA" against "same genes, same heart"). I coded two ideas there, although the sheet says one idea per tested question.
3. `origin` for beings mutated after birth (TMNT).
4. `expression` when the designed trait partly shows and partly does not (Playdate: strength yes, emotionlessness no; coded `partly`).
5. `access` when clones are made for a purpose but no ordinary person meets the intervention (Playdate: coded `imposed`).

## (d) Units too thin to code
None (no series).

## (e) Minutes per work
- tt17079354 Twovix: 12
- tt8589698 TMNT: Mutant Mayhem: 14
- tt31425731 Playdate: 13
