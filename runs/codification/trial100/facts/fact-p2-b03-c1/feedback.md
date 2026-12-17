# Feedback, fact-p2-b03-c1

## (a) Rules that were unclear
1. **Pathogen damage technique** (tt0067525, "The plague kills the majority of the population through asphyxiation"): a pathogen that only kills is a `damage` (§5.1 A2), but the sheet does not say whether its technique is `contagion` or `biologic`. I chose `contagion`.
2. **expression on a pathogen's modify** (tt0067525, actions 3, 16): the agent is a nonvolitional pathogen with no design or prediction. The validator warns about `not_applicable`; I kept it, because no agent designed or predicted anything.
3. **stance on a reveal whose topic is knowledge** (tt0070948, action 17): the validator called stance "a choice" on a `reveal` about `knowledge`. The sheet asks for a stance only when the topic is an idea or practice. I wrote `not_applicable`.
4. **Story-world order under time travel** (tt0694233): McDee "died in a fire in the company's early days", yet Steel argues with his manifestation in his 1930 lab during the 1980 party. G6 does not say how to order acts in a time-slip story.
5. **Agent of an act done under compulsion** (tt0750229, "Wonder Woman, using her lasso of truth, forces Von Klemper to start the 'reversal process'"): the sheet does not say whether the agent is the person compelled, with the compeller as instigator, or the compeller.
6. **Reversing a making** (tt0750229, "uncloned"): no act fits it. I coded it as a `damage` with technique `cloning`.

## (b) Values needed
- An argue topic for a political cause or plan that is not a heredity idea or a genetic practice (tt0750229: the clone urges "a world at war"). I used `practice` and filed a proposal.
- A relation for a business partner or an accomplice (tt0694233: Mullrine and McDee; tt0070948: "Friend was my accomplice"). I used `partner_of` for the first and left the second out.

## (c) Where the sheet did not decide (ranked)
1. Ordering acts in a time-travel story (tt0694233).
2. Genetic status of beings "turned into mutants" by a plague the sources never call genetic (tt0067525). I followed the key: modify{contagion} → trait_variant, induced.
3. Whether the Eternals' rebuilding makes the whole population `cloned`/`clone` when the dossier does not say who has died and been rebuilt (tt0070948).
4. Valence of a death the patients welcome (tt0070948: Eternals "welcome death as a release"). I chose `benefit`, from the patient's side.
5. Agency of an AI that runs a society (tt0070948, the Tabernacle): `intentional` or `instinctive` (programmed).

## (d) Units of series too thin to code
None. All five works are films or single episodes, coded as wholes.

## (e) Minutes per work
Reading the sheets: about 6 minutes, then:
- tt0067525 The Omega Man: 8
- tt0067669 The Resurrection of Zachary Wheeler: 4
- tt0070948 Zardoz: 6
- tt0750229 Wonder Woman "Anschluss '77": 3
- tt0694233 Sapphire & Steel "Assignment Five: Part 3": 3
