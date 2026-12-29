# Feedback, events-b33-c1

- **`released`, when a weapon is let out to be used** (tt0272880 DN; also tt0744056 CH, lured away by an enemy). "Lets it out or frees it on purpose" covers both freeing and deploying. I coded `yes`, which then forces `judge_release`, `consequences` and the after-break fields.
- **`gets_loose` / `escapes`, when the being is at large and the files do not say how** (tt15360764 CH, WH). I used `other_loss: yes` with both `not_shown`; the harm is then absent from `harm_after_break`.
- **`controlled`, for a group with one captured member** (tt0067525 FA). One captive makes the whole group `controlled`, `used` and `confined`.
- **`controlled`, where the maker only hands over a power** (tt13721828 YD). "Whoever made it" is a controller even if there is no later hold. For a doctor treating a patient (tt0272880 JN) I said `no`; the sheet does not separate the two cases.
- **`made_for_others`, for a being made by a thing** (tt0261463 TO, made by the robe). It is unclear whether that is a maker with purposes, and whether `judge_making` applies.
- **`made_for_others`, for an accidental making followed by deliberate shaping** (tt0260320 RK). I coded the making only.
- **Captivity unrelated to the change** (tt8806524 PI). House arrest and an FBI cell fill `confined` and `released`, though they have nothing to do with the genetic code.
- **`body_taken`, for powers put to use by deceit** (tt0261463 YK). It overlaps with `used`.
- **`claimed_as_property`** (tt0078062, all beings; tt13721828 AK). It rests on phrases such as "they're things" and "a key asset of the company"; how explicit a claim must be is unclear.
- **`out_of_control_as`, for beings that serve a villain throughout** (tt14759062 OR, AC; tt0272880 DN). `not_applicable` hides that they are a threat; only `danger` shows it.
- **Beings whose main story is in another film or in episodes without a dossier** (tt13721828 JY; tt8806524 SJ). Many fields are `not_shown` for lack of files.
