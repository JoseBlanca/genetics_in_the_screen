# Feedback of facts-d02-c2

## (a) Unclear rules

- **A natural germ kept in a research laboratory, spilled by accident** (*Alpha Male*: "A flu sample kept at the facility spills on Gale and starts the outbreak"). §5.4 makes a natural germ genetic when researchers "develop, hold or deploy" it "as a weapon". Here nobody holds it as a weapon, yet the settled fields make `genetic` central. I coded the spill and the spread as genetic, `biologic`, with the strain's origin `natural`. The sheet should say whether holding alone is enough.
- **`trait` when a germ only sickens** (*Alpha Male*, actions 4, 5, 14). `disease` or `none`? I used `disease`.
- **`trait: origin` for a natural laboratory strain** (*Alpha Male*, action 21, Gale's account of the spill). The value speaks of something "made, changed or natural", not of "it came from a laboratory".
- **`practice_status` with an unnamed performer.** The sheet says "an unnamed person is a human agent"; the validator warns when the agent is `not_stated`. Five warnings in *Alpha Male* are left for this reason (actions 8, 12, 17, 18, 22).
- **Pairing the last two animals** (*Rio*: "to bring the two of them together to save their species"). The sheet gives it to `nature_practice` when nothing is said of heredity; the settled fields list `genetic` as a mention for the same act. No action of *Rio* has the field `genetic`.
- **Talking animals** (*Rio*). They are persons to each other and animals to the humans. The rule that consent does not apply to animals in `nature_practice` hides that Blu protests and Jewel wants to leave.
- **A made animal released as a weapon** (*Kaappaan*: "planning to release male and female locusts in Thanjavur"). A made germ's release is genetic, a made creature's is not; altered insects used as a weapon are between the two.
- **A project destroyed by killing its animals** (*Kaappaan*: "Kathir destroys the train carrying them"). A3 gives `damage`, A7 gives `halt`. I coded both.
- **A film told as a long flashback** (*Kaappaan*: "The film opens with Kathiravan (Kathir) blowing up a moving goods train; the rest tells what led to it"). Read literally, `backstory` would be `yes` for nearly every action; I wrote `no`.

## (b) Values missing

- `affiliation`: a conservation body (*Rio*, Túlio's centre). Proposed in the file.
- `practice_kind`: a pest bred or released to do harm (*Kaappaan*). Proposed in the file; `species_introduction` used.
- `profession`: whoever orders a practice of nature without doing it by trade (a sheriff, a businessman, a prime minister). `other` or `amateur_practitioner` used.

## (c) Where the sheet did not decide, ranked

1. *Alpha Male*: whether an accidental spill of a natural laboratory strain is genetic.
2. *Kaappaan*: `defends_nature`, when a farmer defends farmland and an entomologist's finding is only part of what he knows. Coded `no`.
3. *Kaappaan*: field of the release of the altered locusts. Coded `nature_practice` only.
4. *Rio*: field of the throw that tests whether instinct makes Blu fly (`nature_study`, or `genetic` as a test of an inborn nature), and whether that idea is one the work is built to test. Coded `nature_study`, and the idea as built to test.
5. *Alpha Male*: whether the first lockdown, before the flu, is a medical isolation. Coded field `none`.
6. *Rio*: how much of the smugglers' story is on the thread. Coded the theft, the wound and the rescue in the air.

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

From the clock at the start and end of each work, rounded:

- tt0612018 *Alpha Male*: 2 (reading of the sheet not included)
- tt1436562 *Rio*: 1
- tt8411144 *Kaappaan*: 2
