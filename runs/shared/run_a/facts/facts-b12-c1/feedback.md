# Feedback, facts-b12-c1

Work: tt3475192, La Virgen de la Calle.

## (a) Unclear rules

- **Paternity secrets and the `genetic` field** (§5.4, appendix case of the clinic's secret). Telling or hiding
  whose child it is would be `reproductive` and `genetic` (`trait: kinship`), but the settled fields have no genetic
  record, the dossier says "Genetic. None found", and the validator rejects a genetic act without a genetic record.
  I followed the settled fields. Passage: "it is Juana who carries Mauricio's baby (ch. 31, 32)".
- **`practice_status` on an inquiry** (§5.5). Finding out who was inseminated carries out no practice, yet the
  validator does not accept `not_applicable` on a `discover` of a field. I wrote `not_stated`. Passage: "the two try
  to find out, while the nurse involved hides the information (ch. 14, 15)".
- **`expression` on an ordinary insemination** (§5.5). No trait is designed or predicted, so I left
  `not_applicable`; the validator warns about it.
- **An order whose execution is not told** (§5.2, "plans never carried out"). "He orders Rosa followed and the
  clinic destroyed (ch. 10)": no source says the clinic was destroyed, and it works in ch. 65. No `halt` coded.
- **Declining a legal complaint** (§5.2, declining). "Juana refuses to lodge a complaint against the clinic
  (ch. 70)": the rule speaks of tests, treatments and help only. Not coded.

## (b) Values missing

- `purpose`: nothing fits an abortion wanted so as to go on studying. Used `protect`; proposed `end_pregnancy`.

## (c) Places where the sheet did not decide, ranked

1. Whether secrets about paternity are `genetic` when the settled fields leave genetics out (seven actions).
2. The agent and success of an insemination done to the wrong woman (action 3): Gonzalez and Carmen, `partly`.
3. How many of the tellings and concealments of one secret to code in a 120-chapter serial: 26 actions against a
   target of 15.
4. Whether "the doctor" of the summaries is always Gonzalez (actions 4 and 21).
5. `access` for a surrogacy arranged at an ordinary clinic when nothing is said about who can have it.

## (d) Units too thin to code

None: the series is one storyline. Its end is missing (chapters 71–120, the birth and the ending are in no source),
so `coding_basis` is `thin`.

## (e) Minutes per work

- tt3475192: about 4 minutes, by the clock from the first reading to the last validation.
