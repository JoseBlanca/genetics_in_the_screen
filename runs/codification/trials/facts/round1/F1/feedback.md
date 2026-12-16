# Coder F1: feedback on the facts sheet (round 1)

## (a) Rules that were unclear

1. **Consent when a guardian refuses and the agents are the ones deceived** (§5.6). *Okja*: "Mija asks to be returned to the mountains, but K purposely mistranslates, telling the group Mija agrees". The animal cannot decide. Its guardian refused, and the agents were misled about that. `proxy_deceived` means a guardian who was misled into consenting, so it does not fit. I chose `no_one`. The same problem came up in *Looking for Eternity*: the father refuses, is then deceived into thinking the embryos were destroyed, and the embryos are cloned (`no_one`).
2. **The dead as a source** (§5.6). *Creator*: cells of a wife who "died in childbirth 30 years earlier". The key does not say whether a dead source is `no_one`, `not_applicable` or `not_stated`.
3. **A drug that undoes a genetic modification** (§5.4 says "a drug ... not genetic"). *One Piece*: Sora "secretly took a drug to counteract" the surgery that manipulated the foetuses' Lineage Factor. The act changes what the genome becomes (A2 `modify`), but the technique rule says a drug is not genetic. I coded `modify`, technique `not_stated`.
4. **Killing by a genetic mechanism**. *Forbidden World*: the creature injects "the Proto B DNA strain, which then proceeds to remove all genetic differences within specific cells". A2 (the genome changes → `modify`) comes before A3 ("a killing is always damage"), and "first yes wins". I followed the pathogen rule (only kills → `damage`, technique `biologic`). The order of the key and the killing rule pull in opposite directions.
5. **Forgoing a partner versus forgoing children** (§5.2). *Dobie Gillis*: Poppy says "they cannot be together, because she fears those traits will pass to her children". The hard case says forgoing children is `prevent`, but what she does is refuse a bond (`reject`). I chose `reject`, by_heredity yes.
6. **story_end fates for a stated but open ending** (§4.3). *Never Let Me Go*: Kathy is "left alone as her own donations begin". *Looking for Eternity*: Antoine is left "washed up". Neither is death, transformation, captivity, freedom, gain or `loss` as defined (bonds, standing, wealth), yet "a stated ending always has its action". I forced `loss` both times.
7. **A product of a made population** (§4.1 origin). *Okja*: a piglet born to two super pigs. "A member of a made population takes its origin" would make it `engineered`, although it was born by ordinary mating.
8. **Organisations' narrative_role**. The *Jurassic Park* example gives InGen `not_applicable`, but dossiers call companies "the primary antagonist force" (*Okja*'s Mirando). I used `antagonist`. In units, I could not tell whether an organisation's `not_applicable` also has to be a per-unit list.

## (b) Values I needed that the lists did not have

- `story_end.fate`: for a fate that has begun and is certain but has not ended (doomed donor, hollow success). Proposed in *Never Let Me Go* as `condemned`.
- `relation`: a blood relative other than parent or sibling (uncle, grandparent). *Good Fight*: "Ri'Chard Lane's 11-year-old nephew Dustin" (proposal `genetic_relative_of`).
- `relation`: a bond of care between a person and an animal. *Okja*: Mija and Okja. I used `rearing_parent_of` as the nearest value.
- `affiliation`: no value for a school (Hailsham) or an activist group (the ALF). I used `unknown` and `community`.
- `expertise`: no value for a teacher (Miss Lucy, Mr. Pomfritt). I used `lay`.
- `purpose`: no value for exposing wrongdoing or campaigning (the ALF, a lawsuit to redress discrimination). I used `inform`, `heal` and `punish`.

## (c) Places where the sheet did not decide and I chose (ranked)

1. *One Piece*, units and segmentation: two arcs (Whole Cake Island with the Vinsmoke backstory and Sanji's Wano awakening, and Egghead). Even after merging, that gave 19 + 17 actions. The rules that say never to drop an action (maker against product, product against maker, ideas under test, ends of stories) keep the count above target.
2. *Never Let Me Go*: whether harvesting is `by_heredity` (done because of made status) and whether resigned adult clones' consent is `coerced`. I also coded separate harvest actions for Ruth, Tommy and Kathy so that each story_end has its own action, against S3's "repeated identical acts, one action".
3. *Good Fight*: refused funding and refused trial places all became "declined care" (`care` stopped). I counted the NIH's race-based underfunding as `by_heredity: yes` because of ancestry. The line between heredity and race is not drawn.
4. *Looking for Eternity*: IVF consent `unaware` and `experimental: yes`, taken from a sentence that describes the clinic's world in general rather than this couple.
5. *Creator*: a cloning that is abandoned (EN source) or succeeded and was then interrupted (FR source). I coded a `create` with no product and success `stopped`.
6. *Forbidden World*: the creature's death "is slain when it eats" has no named agent (`not_stated`).
7. *Okja*: forced breeding coded as `use` {selection}, by_heredity yes. The dossier's genetic-elements section says this breeding produced the rescued piglet, which contradicts the synopsis.
8. Portrayal labels: whether "obsessed with making a clone [wikipedia_en]" (*Creator*) counts as a sourced label or as a plot statement. I coded `obsessive` (label).

## (d) Rules I never needed, or that felt redundant

- Never used: `anthology`, `thin`, `minor` coding bases; the serial-part rule; `by_omission` (always `no`); `gender`; `access` per society; `substitute`; `swap`; `recombination`; `mutagenesis`; `S10` (agents of a transmit) was used only once.
- `revealed_late` on relations largely repeats the actions' `revealed_late`.
- `trait_basis` repeats the source tag already quoted in `evidence`.
- The five portrayal traits were almost always `not_stated`. Only dossier labels filled them, and those are mostly Wikipedia adjectives ("eccentric", "cruel", "disturbed").

## (e) Minutes per work, and the sheet's length

| Work | Minutes |
|---|---|
| Okja | 4 (plus about 3 reading the sheet and writing a helper that fills defaults) |
| Never Let Me Go | 2 |
| The Good Fight | 2 |
| Looking for Eternity | 2 |
| One Piece | 5 |
| Creator | 1 |
| Forbidden World | 1 |
| Dobie Gillis | 1 |

(Wall-clock minutes, as an agent.) The sheet is dense but usable. The order of work and the key in §5.1 were what I used most. The things I had to look up repeatedly were consent (§5.6), which slots apply to which agency (§5.3), and the defaults table in the format file. Without a helper that fills defaults, a full participant record has about 30 slots, and most of them are sentinels. That is where the length shows, and where hand coding would make slips. The hard-case table and the near-miss table were the most useful parts. The story_end fates and the `consent` key need the most work.
