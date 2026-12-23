# Feedback, facts-b07-c1

## (a) Rules that were unclear

- **Events undone by time travel** (tt0698552, "Parker has to return seven days backwards to prevent this catastrophic event"). G6 asks for story-world order but does not say how to code a timeline that is erased. I coded the first timeline in full, then the second, and gave no `story_end` to a man whose death is undone.
- **Declined acts** (§5.2) name only tests, treatments and help. Two cases fall outside: a bribe that is itself a cloning (tt0126245, "offering her an exact copy of her son"), coded as a `create` stopped; and a government that will not destroy a germ stockpile (tt0120786, "You should've destroyed this stuff like I told you"), not coded.
- **Theft of a made germ** (tt0120786, "Technician snuck out with a culture"). §5.4 makes its "release, spread and use" genetic; it does not say whether stealing or selling it is. I used `biologic`.
- **A natural germ mutated in a laboratory** (tt0698552, "we do create mutations to determine possible cure scenarios"). When the stolen strain is not said to be one of these, the sheet does not say how far to infer. I coded `create` by `engineering`.
- **`access` in a clandestine experiment** (tt0126245). "Imposed" speaks of people who cannot refuse, but the examples are institutions. I used `imposed`.
- **Validator warning on ordinary insemination** (tt0126245, action 1). It asks for an `expression` on every `create`; by §5.4 this one is not genetic, so I left `not_applicable`.
- **`stance` on `reveal`**: it is listed as having a default where it does not apply, yet the validator requires it to be written on every `reveal`.

## (b) Values needed and not in the lists

No formal proposals were made. The closest values were used for:
- giving a child up for adoption (tt0116324): `reject`;
- giving back to someone the place an impostor held (tt0157262): `care`;
- sending someone back in time to avert a disaster (tt0698552): `care`.

## (c) Where the sheet did not decide, ranked

1. tt0698552: both timelines coded, or only the one that stands.
2. tt0157262, action 17: the act and agent of the President's restoration. The source says only "the President is replaced".
3. tt0116324: `complete` or `minor` for a search for biological parents with no genetic science.
4. tt0126245, action 10: the refused offer of a cloned son.
5. tt0120786, action 1: Wesley as co-maker of the virus. He admits making things that were stockpiled, not this one.
6. tt0120786, context: `race_ethnicity` for a hereditary explanation raised in one exchange and then rejected.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

From the clock, rounded; reading the sheets is not included.

| Work | Minutes | Actions |
|---|---|---|
| tt0116324 Flirting with Disaster | 2 | 14 |
| tt0126245 Cloned | 2 | 12 |
| tt0120786 The Patriot | 1.5 | 15 |
| tt0698552 The Gettysburg Virus | 1 | 13 |
| tt0157262 2001: A Space Travesty | 1.5 | 17 |
