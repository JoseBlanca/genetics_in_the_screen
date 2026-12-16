# Feedback: fact-p1-b06-c1 (tt0866432 Painkiller Jane)

## (a) Rules that were unclear
- **§2 units, premise episodes.** The enrichment table has a row "episode (premise)" that lists ten Neuro-of-the-week episodes together. "Each stand-alone genetic episode the dossier describes is a unit" could make all ten units. I folded them into the Neuros arc (see d). The sheet should say whether a premise-only episode is a unit.
- **§4.1 origin for adults changed by an experiment.** Roberts's "original subjects" were existing people changed in trials. `origin` asks how a being came to exist, so I coded `natural` with an `induced` trait_variant. But S1(b) calls such beings "products" ("made, cloned, engineered, changed"). Should a changed adult be `engineered`?
- **S9 vs "a subordinate who only executes".** Jane leads the attack on NICO under Roberts's mind control ("It's possible she's not acting on her own will"). The rule against coding a henchman makes Roberts the only agent. Then the protagonist's own act disappears from the agents list.
- **§5.5 expression on a `transmit` with no predicting agent** (Gabriella to Kristoff). No value fits cleanly. I chose `partly` ("the inherited ability can be different from the mother").
- **Chipping as genetic.** The chip is an electronic device, but it is used because of a genotype found by DNA test. The by_heredity rule makes it genetic, with technique `none`. That is correct by the sheet, but it puts a non-biological act at the centre of the genetic thread.

## (b) Values needed that the lists did not have
- `variant_origin: contested`. For Howie, characters say "random mutation" (new_mutation), while the arc says the Neuros were induced by Roberts. I used `not_stated`.
- A relation for **maker → product** (Roberts → Jane) that is not genetic parenthood. None exists, so I coded none.

## (c) Where the sheet did not decide, ranked
1. Units for a premise series whose genetic content is mostly one recurring act (DNA test, then chip).
2. Whether Jane is a `create` or a `modify`. "He created me" plus her mother's "Even before you could talk, I knew you were different" point to `create`. But "second generation" puts her after Neuros that appeared only six years earlier, so the story-world order is inconsistent.
3. Mind control by a maker over a product (Roberts over Jane). I coded `use`, by_heredity yes, revealed_late yes.
4. Technique for Roberts's experiments: he says "Genetic research", but Brian names a growth-hormone "supervariant". I coded `engineering`.
5. Whether to code the last scene's Vono-Bar ("neurological enhancement"; a "Neurovirus" only in the German article). I left it out as a plan not carried out.

## (d) Series units too thin to code
- S1E2 "Toy Soldiers", S1E3 "Piece of Mind", S1E5 "Nothing to Fear…", S1E9 "Trial by Fire", S1E11 "Ghost in the Machine", S1E17 "Playback": the premise only (a Neuro test, the chip). They are folded into the Neuros arc's group actions; S1E3 also gives Simon's argue and Andre's blank chip.
- S1E10 "Portraits of Lauren Gray", S1E12 "Something Nasty…", S1E13 "The League", S1E21 "Reflections": one or two genetic lines each (the progeria DNA test, switched samples, "the genetic pattern is mutating", identical twins). These are coded as single actions in the Neuros arc where on the thread (the progeria test, the twins' reveal), and otherwise left out.
- S1E16: a clip show, no dossier.

## (e) Minutes per work
- tt0866432 Painkiller Jane: about 55 minutes. There were 21 episode dossiers to read, which took most of the time.
