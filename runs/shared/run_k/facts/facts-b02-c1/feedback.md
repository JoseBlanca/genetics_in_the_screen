# Feedback, facts-b02-c1

## (a) Rules that were unclear
- **`practice_status` with agents who are not human** (tt0063442, "apes treat Taylor's wound"). §5.5 gives `not_applicable` to "acts with no human agent". In this film the scientists and clinicians are apes, and the story says how usual each practice is. I followed the rule literally on 8 actions; the values I would otherwise have given are in the file's first doubt.
- **`animal_experiment` when the subjects are humans held to be animals** (tt0063442, "studies of these animals' cerebral functions"). The sheet does not say whose view decides. I coded `no`, although `cost_to_animal` still had to be given on the act of nature study.
- **S1 (f) against the agency key** (tt0070531, "They want you."). S1 (f) says `instinctive` for the animal studied; §5.3 says `intentional` for one that deliberates. I used `instinctive` for the first attack and `intentional` afterwards.
- **Fighting animals with what a study found** (tt0061550, the sound attack; tt0070531, the spray, the sound, the queen). §2.1 includes studying animals in order to fight them, and leaves out killing pests by itself. It does not say where the use of the finding falls. I coded `none` in tt0061550, and in tt0070531 `nature_study` for the spray and the sound only.
- **Threats and orders not carried out** (tt0063442, the gelding and the brain operation). "Plans never carried out: not coded", but an order stopped by an escape looks like `success: stopped`. I coded both.
- **`profession` of someone who only pays or orders** (tt0061550 Funazu, tt0063442 Zaius). The validator asks for a profession of whoever is the agent of a `nature_study` act, even a concealment or a refusal. I wrote `other`, though neither studies nature.

## (b) Values missing from the lists
- `claim`: **descent** (which kind of being came from which, whether species change): tt0063442, tt0075425. Coded `group`.
- `affiliation`: **foundation** (a private funder of research): tt0069946. Coded `corporation`.
- `relation`: grandparent (tt0070531). Coded `rearing_parent_of`.

## (c) Where the sheet did not decide, ranked
1. tt0063442, action 5: Landon's operation, `damage` or `care`. The story leaves the purpose in dispute and `act` takes no `contested`.
2. tt0070531: the agency of the ants.
3. tt0063442: `practice_status` and `animal_experiment` in a society of apes.
4. tt0075425, action 12: whether the boy's answer about the ship is on the thread.
5. tt0061550 and tt0070531: the field of fighting the animals studied.
6. tt0070531, action 18: a `halt` when no sentence says that the project ends.

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
From the clock, reading included; the works overlap a little, because the next dossier was opened while the last coding was validated.

| Work | Actions | Minutes |
|---|---|---|
| tt0061550 | 15 | 2 |
| tt0063442 | 20 | 3 |
| tt0069946 | 17 | 2 |
| tt0070531 | 20 | 2 |
| tt0075425 | 12 | 1 |

Notes: in tt0075425 the `order` numbers skip 11 (nothing is missing). Each `central_conflict` was written before its coding and not changed.
