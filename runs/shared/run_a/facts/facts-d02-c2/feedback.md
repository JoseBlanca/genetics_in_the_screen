# Feedback of facts-d02-c2

## (a) Rules that were unclear
- **A failed insemination** (tt0109193, "inseminated with her husband Bill's sperm after HCG shots"; later "finds no pregnancy"). A `create` has a product, but none ever existed. Coded `create`, `failed`, with no product; the validator warns.
- **`expression` on an ordinary insemination** (tt0109193, tt0251474). No trait is designed, so I wrote `not_applicable`; the validator warns on each one. The sheet (§5.5) does not say which value to use.
- **Consent of a patient who declines his own care** (tt0121490, "Raffi refuses to go now"). The patient is the decliner and the consent key has no value for it. Coded `agreed`.
- **`argue` needs one topic, an idea or a practice**, but some speeches urge a private course: Nora "confronts her for abandoning Heather" (tt0251474), Amnon says Raffi "must go to her himself" (tt0121490). Both left out, though they are turns of the story.
- **Blood priority in a custody ruling** (tt0251474, "Florida law gives blood relatives priority"). `by_heredity: yes` seems to fit "lineage", but it makes the ruling a genetic action in a work where genetics is a mention. Coded `no`.
- **Money taken from a client** (tt0527351, "a cheque to The Wellness Centre was cashed"). `use` or `damage`: the key does not name theft from a person.
- **Illness and failed care** (tt0251474): which comes first in `order` when the death follows the care but the care answers the illness.
- **Unlabelled speakers** (tt0121490, tt0527351): coded with agent `not_stated`; the sheet does not say whether to create a participant for "one of the parents".

## (b) Values needed and not in the lists
- `social_axis`: sexual orientation (tt0251474); coded `sex_gender`, with a proposal.
- `claim`: harm to children from the kind of household they grow up in (tt0251474, the professor); coded as a `reveal` on a knowledge topic.
- `purpose`/`success`: a contested aim (tt0527351, the counsellor wants to help or wants the money); coded `not_stated`.

## (c) Where the sheet did not decide, ranked
1. Whether what follows from an insemination or a disabling wound (custody suit, broken love story) is on the thread (S1 b): tt0251474 actions 10 to 19, tt0121490 actions 13 to 16.
2. A doctor's false diagnosis: `conceal` or a failed `discover` when the dossier does not state his knowledge (tt0109193, actions 7 and 10).
3. The settled fields against the files: tt0251474 has grief therapy (psychological) and the professor's research (mind, not stated) in its enrichment, but not in its settled fields.
4. `by_heredity` for kinship by blood in law (tt0251474).
5. A psychiatrist who counsels his family and friends at a party: `psychiatric` or `none`, one action or four (tt0582375, action 5).

## (d) Units too thin to code
None: no work is in units. tt0121490 is `thin` because its ending is not told.

## (e) Minutes per work
From the clock, to the nearest minute; checks at the end are not included.

| Work | Minutes |
|---|---|
| tt0109193 (with the reading of the sheets) | 3 |
| tt0121490 | 1 |
| tt0251474 | 1 |
| tt0527351 | 1 |
| tt0582375 | 1 |
