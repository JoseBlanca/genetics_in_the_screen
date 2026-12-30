# Feedback, facts-b25-c2

- **Sham treatment whose patients are the donors (tt32123395 Altered).** The camp is presented to the Specials as treatment, but it harvests them for somebody else's remedy. "What whoever gives it presents as a treatment is one" and "donors are never recipients" pull apart. I coded both: they pay for T1 and are the recipients of T2. In such a case `harm_from` is also unclear: the harvest is at once the "remedy" and the carer's abuse (I chose `carer`).
- **`stopped` or `not_told` (Altered).** A remedy is developed, praised, and the programme shut down, with no recipient told. I chose `stopped`.
- **Cosmetic or disguising surgery (tt0067847 They Call It Murder).** The sheet does not say whether it is a treatment. By the definition (cure, relieve, protect) I left it out, so the work has none. Nor does it say whether "presents as a treatment" covers a lie told to outsiders.
- **Laboratory animals and monsters (tt18412256 Alien: Romulus).** "Animals that the story treats as somebody" is hard to judge: I counted the rat and not the Facehuggers. For an animal, `pay_risk` is forced to `deceived` ("or forced"), which reads oddly.
- **Unborn children (Alien: Romulus).** A foetus harmed by the mother's treatment is neither recipient nor payer, so its harm has no slot.
- **Brain-dead donors (tt15528002 Vinodhaya Sitham).** I read them as living bodies without a mind that lose parts, hence `given` and `mindless_only`.
- **Supernatural stays of death (Vinodhaya Sitham).** Unclear whether more days of life count as a cure; left out.
- **Benefit without a line crediting the remedy (tt0183355 Killing Moon, the serum).** I applied "well afterwards" and gave `yes`.
- **Breach by attraction (tt7140738 Falsettos).** Unclear whether a carer's courting of a patient is a breach in itself.
