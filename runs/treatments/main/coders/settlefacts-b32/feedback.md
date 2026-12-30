# Feedback, settlefacts-b32

What the sheet does not settle:

1. **Stance when consent is only implied** (tt0488886, chemotherapy). "Going to one's own treatment freely is `agreed`" and "silence is `not_stated`" both fit a patient who goes through a year of treatment without a line on her consent. I chose `agreed`, because she was free to refuse the operation and did.
2. **Benefit when the illness is invented** (tt0092733, operation for a false infection). There is nothing to cure, so `no` and `not_told` both fit. I chose `not_told`: no result is told.
3. **`genetic` together with `medical`** (tt0076590, neutral field grafts). `medical` is "any other care of the body", which suggests that `genetic` excludes it, but the slot is a list. I chose `genetic` alone.
4. **Adding a treatment that was in preparation** (tt8189142, the Indian monk's medicine). The rule on additions asks for one "given, tried or refused"; the next rule counts a preparation that never reached the patient. It is not said whether the second applies to treatments missing from `treatment_acts`. I kept the monk's medicine and left out the heartbreak grass, only agreed on.
5. **A test subject who is cured** (tt8800384, Maks). He is tied up to be studied, drinks the remedy by accident and turns back. I counted him as paying in `pay_test`, not as a recipient.

Smaller points:

- Whether acts around a treatment (an objection, a harm by the carer, an announcement of the cure) belong in `orders`. I kept only those that prepare, supply or give it (tt0061496, tt0076590, tt8800384). In tt8189142 both coders put the crimes for the pill in `orders`, and I kept them.
- `lasts` when the recipient dies at the end from a consequence of the treatment (tt0076590): `lost_later` by all three readers, but not foreseen.
