# Feedback, facts-b03-c1

## (a) Rules that were unclear

- **Organs taken from one person to treat another** (tt0076361, "Katherine drugs Dan and Chaney takes his eyes"). Coded as two actions, a `use` of the donor and a `care` of the recipient. The sheet has no rule for a transplant; one action with two patients (`source` and `affected`) is also defensible. The choice doubles the count of actions.
- **`experimental` against `medical_research`** (tt0076361). §2.1 gives an untried treatment "only to save this patient" to `medical`; here the surgeon also wants to know why the eyes are rejected. Coded with both fields, on the donors as well as on the daughter.
- **Examining a corpse** (tt0076361, "A doctor at the scene tells Detective Simon that her eyes were removed some time before"). §2.1 keeps it out of the field; the dossier and enrichment list it under medical. Coded `none`.
- **`practice_status` with an unnamed agent** (tt0080966, action 13, "Urged to draw with a brush held in her mouth, she does so"). §5.5 says that an unnamed person is a human agent; the validator warns that `not_stated` is no human agent. The value was kept, and the warning remains.
- **A layman's experiment on himself** (tt0086978, "does it again on purpose, to remember where he heard the car"). `practice_status` is `not_applicable` for an inquiry by someone who is no scientist, but this act does carry out a practice of the field. Coded `unheard_of`.
- **Agency of a child with powers** (tt0083863, "casts a spell on supermarket goods"). Whether the acts are willed is not said: `not_stated`, but then the outcome's `foresight` can only be `not_applicable`.
- **Consent of an unconscious patient** (tt0084673, Grady; also the emergency cases). The key asks for "mind and life stage"; it does not say whether being unconscious means "could not decide". Coded `not_stated`.
- **Access of ordinary medicine** when the driving act is a crime or a single trial (tt0076361, tt0086978): `universal` follows "ordinary medical care", `not_applicable` follows "no intervention ordinary people meet".

## (b) Values needed that the lists did not have

- `act`: a public recognition (prize, exhibition) that ends the protagonist's story (tt0080966, "Joni wins an art prize"). Coded `accept`; proposed `honour`.
- `technique_care`: rehabilitation or physical therapy (tt0080966, "works with a physical therapist, Barbara"). Coded `other`.
- `story_end.fate`: a lasting injury (tt0076361, the surgeon is blinded). Coded `transformation`.

## (c) Where the sheet did not decide, ranked

1. Transplant from an unwilling donor: one action or two (tt0076361).
2. Later acts of a treated person made possible by the treatment, not caused by it (tt0086978: the revenge, the witnessing, the rescue). S1 (b) speaks of acts that "come from the treatment"; coded through S1 (c).
3. What a treatment did, when the only evidence is a garbled accusation (tt0083863, "A mistake of the treatment!"). Coded as an unforeseen harm, with a doubt.
4. The end of a project with no sentence that says so (tt0076361: the surgeon is blinded and the captives leave). No `halt` coded.
5. `coding_basis` `thin` for a film with 15 codable actions but no known ending (tt0083863). The rule says "no resolution stated", so `thin`, although the word suggests a poor dossier.
6. Prayer for a cure in a medical story (tt0080966): field `none`, kept because it answers the failure of medicine.

## (d) Units of series too thin to code

None: the five works are films.

## (e) Minutes per work

From the clock, in one session of about nine minutes; the correction of the first film overlapped with the second and third.

| Work | Minutes |
|---|---|
| tt0076361 Mansion of the Doomed | about 3 |
| tt0080966 Joni | about 1.5 |
| tt0083863 Demon Is on the Island | about 1.5 |
| tt0084673 Shocktrauma | about 2 |
| tt0086978 Blind Date | about 1 |
