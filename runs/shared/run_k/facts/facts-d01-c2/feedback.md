# Feedback, facts-d01-c2

## (a) Rules that were unclear
- **Two actions for an experiment that changes genes** (§5.2). Written for "subjects"; unclear whether it holds for an animal. tt0055058: "He gives Konga the serum made from the carnivorous plants, and Konga grows to the size of a large ape". Coded as `use` + `modify`.
- **A product used to kill as a test** (§5.2, §5.5). tt0055058: "he admits it and calls it a test of obedience". Coded `damage`, field `none`, `animal_experiment: no`, though `animal_experiment` is `yes` for "tests a product, in whatever field".
- **S1 (f) and other animals.** tt0078203: the cougar and the grizzly attack the party but are not the animal studied. Left out, and with them the only `medical` act.
- **`defends_nature`.** tt0076271: "Diane objects that it will make things worse and proposes natural predators". She opposes the pesticide from a finding, but also wants to be rid of the spiders. Coded `yes`.
- **A cause known only from a character's explanation.** tt0076271: DDT killing the spiders' prey. Coded as a backstory action, though only Diane says it.
- **`practice_status` with an unnamed agent.** The sheet says that an unnamed person is a human agent; the validator warns on tt0076271, action 20 ("someone calls for ammonia"; agent `not_stated`). Left as `not_stated`; the warning is the only one remaining.
- **`stance` on a `reveal` about knowledge.** The format lists `not_applicable` as a default that may be left out; the validator asks for it to be written.
- **`changes` of a relation.** The format describes them as `status`, `after`, `because_of`, but shows no example; `{"trait": "status", "value": "begins"}` is refused, `{"status": "begins"}` accepted.

## (b) Values needed and not in the lists
- `claim`: an idea on how living kinds came to be (fixed, or changing and descending from one another). tt0075425; coded `body`, with a proposal.
- `profession`: a scientist who studies nature and whose profession is not told, not even as biologist (Uhl, Sharman, Evans). Coded `not_stated`.

## (c) Where the sheet did not decide, ranked
1. The end of tt0075425: the boy's answer ("The Good Lord says I am to have the ship, Father.") settles the central conflict but is on no field's thread, so the coding does not show it.
2. The three killings of tt0055058: tests of the product or ordinary killings.
3. `defends_nature` in tt0076271.
4. Agency of a creature whose mind the story leaves open (tt0078203): `instinctive` by S1 (f), but its `kind` and `mind` are contested.
5. An open ending under siege (tt0076271): `captivity` or no `story_end`.

## (d) Units too thin to code
None: no work in units.

## (e) Minutes per work
Approximate, from the clock between validator runs; they include writing, not only reading.

| Work | Minutes |
|---|---|
| tt0050084 | 2 (and a later fix of three format errors) |
| tt0055058 | 2 |
| tt0075425 | 1 |
| tt0076271 | 2 |
| tt0078203 | 1 |
