# Feedback, facts-b12-c1

## (a) Rules that were unclear
- **Declining a service that is not help to a patient** (tt0514236, "Refuses the dearer quote and hires a cheaper company"). §5.2 "declining" is written for tests, treatments and help. I coded a `damage` to the rats, `stopped`, by the man who declines, which reads oddly.
- **An ordered practice that turns out to be a pretence** (tt0514236, "The disinfection that follows is a pretence by burglars"). §5.4 says that ordering an act of a field belongs to it; it does not say what happens when nobody ever does it.
- **`practice_status` with a person who is not human** (tt0709402, the alien Paul mends, frees and hands over the falcon). "Acts with no human agent: `not_applicable`" seems meant for germs and animals; it hides that the healing is unheard of ("You don't fuse a broken bone in two seconds with energy.").
- **`stance` on a `reveal`** whose topic is `knowledge` (tt0595616): the validator does not fill it, although the sheet gives `not_applicable`; it must be written by hand.
- **`profession` of whoever ends a practice** (tt0595616, William takes the plant). The validator asks for a profession from the agent of a `halt` with `nature_practice`; a ghost child who ends the work applies no knowledge of nature. I wrote `other`.
- **Power over nature or knowledge of it** (tt0801208, "master of the Plant Kingdom"). A pest released by what is known of it counts; a villain with power over plants is not provided for. I used field `none`.
- **A mention-only field that is part of another field's treatment** (tt0847830, growing food as therapy): the growing was merged into the `care`.

## (b) Values needed and missing
- `expertise`: a practitioner who is neither scientist nor clinician (pest controller, farmer, warden); coded `lay`.
- `technique_care`: diet or food supplement; coded `other`.
- `technique_mind`: occupation or gardening as treatment; coded `other`.
- `social_axis`: refugee or migration status; coded `none`.

## (c) Most important places where the sheet did not decide, ranked
1. tt0709402: the idea tested ("wild creatures must not be interfered with"): `natural_order` is defined for heredity, life and death; `practice` with `denies` was the alternative.
2. tt0595616: who acts at the end, dead William or James possessed; and whether the project's end is a `halt`, which the dossier does not say in words.
3. tt0709402: whether the release of the falcon, done out of feeling for it, is `nature_practice`.
4. tt0801208: whether Evilseed's seeds and vines are `nature_practice` or a power (`none`).
5. tt0514236: how many acts of pest control to code (hunt, declined quote, poison, false disinfection).
6. tt0847830: whether the threat to Kung Sang's plot is on the thread; left out, as its outcome is not stated.

## (d) Units too thin to code
None: no work was in units.

## (e) Minutes per work
Clock time, reading included; the last three were timed together (3.4 minutes) and are split evenly.

| Work | Minutes |
|---|---|
| tt0514236 | 1 |
| tt0595616 | 1.4 |
| tt0709402 | about 1.1 |
| tt0801208 | about 1.1 |
| tt0847830 | about 1.1 |

Remaining warning of the validator, left as it is: tt0801208 action 6, `practice_status` with agent `not_stated`. The one who tries something on the vine is unnamed, and an unnamed person is a human agent (§5.5).
