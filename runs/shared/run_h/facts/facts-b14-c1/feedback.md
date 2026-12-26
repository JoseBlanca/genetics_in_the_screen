# Feedback, facts-b14-c1

## (a) Rules that were unclear
- **A declined examination** (tt15528002: "asks him to stay two days under observation and have an MRI, which he declines"). §5.2 says "the act declined", but all its examples are `care`. Coded `discover`, `stopped`.
- **A patient who delays their own recovery** (tt2524674: "She may go home after her first bowel movement, and tries to put that off"). It is neither a declined treatment nor plainly a `damage`. Coded `care`, `stopped`.
- **Agent when a patient has something done by an untold performer** (tt2524674: "says she has had herself sterilised"). Coded `not_stated`, the patient as `instigator`. The validator then warns that `practice_status` belongs to an act with no human agent, while §5.5 says an unnamed person is a human agent. The value was kept.
- **`by_heredity` for a nature acquired by infection** (tt19766558: "orders to capture "prime Bill Sampler", end the rest of the "brood""). §5.5 lists "status, a designed nature", but an infection is not inherited. Coded `yes`, which makes captures and captivities genetic actions.
- **`practice_status` of a capture by agents** (tt19766558, action 15). §5.5 gives `not_applicable` to an attack by someone who is no scientist or clinician, but the validator refuses it on a `confine` of a field. Coded `not_stated`.
- **Making a germ whose origin only a guess explains** (tt19766558: "My guess is that the designer virus blends with your DNA"). §5.4 makes a germ developed as a weapon a `create`; it does not say what to do when only a character's theory says so. Coded `create`, technique `not_stated`, the virus `origin: contested`.
- **A zombie who keeps his mind** (tt19766558, Bill). §5.3 names zombies as `instinctive`, but Bill talks and plans. Coded `instinctive` when he eats alone, `intentional` when he acts with Shelly.
- **Repeated experiment with a late outcome** (tt16252620: experiments 587 and 588). S3 merges them; the harm that closes the thread is then only an outcome with `after`.

## (b) Values needed and missing
None was needed strongly enough for a proposal. The closest gap is an act for delaying or avoiding one's own recovery (tt2524674).

## (c) Where the sheet did not decide, ranked
1. Whether an acquired, infected nature counts for `by_heredity`: it decides if a capture is a genetic action.
2. What to code when the making of a germ rests on a character's guess.
3. `coding_basis` when the thread of the field closes but the film's ending is unknown (tt1650399: `complete`), or the film's story closes but the thread does not (tt16252620: `thin`).
4. How far a supernatural return from death belongs on a medical thread (tt15528002).
5. Whether a vague sentence about a named nurse ("makes her stay harder", tt2524674) is enough for an action.

## (d) Units too thin to code
No work was in units. tt16252620 is thin: its research thread has no outcome in the episode.

## (e) Minutes per work
From the clock, reading included; the sheets took part of the first. The files were built by small scripts in `scratch/`.

| Work | Minutes |
|---|---|
| tt15528002 | about 1.5 |
| tt16252620 | about 1 |
| tt1650399 | about 1 |
| tt19766558 | about 2 |
| tt2524674 | about 1 |
