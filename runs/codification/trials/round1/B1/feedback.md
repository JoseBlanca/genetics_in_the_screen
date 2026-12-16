# Feedback on conflicts sheet B (coder B1, round 1)

12 works coded, 33 entries. The sheet (about 26 KB) plus three appendices (about 25 KB) worked as a reference, but it is dense. In practice I used the decision key (§2), the thresholds (§3), the entries table (§5), the tests (§6) and the fields (§8) for every work, and the appendices about once per work. Section §1 (creators' view) I read once and then applied from memory. Most of my time went on presence decisions (K1, K5, K6), not on filling fields. The sheet felt about 30% too long for use: the trace brackets and the many near-duplicate tests (§6 and §7 overlap, and the appendices repeat §5) slow lookup.

## Unclear rules and forced choices

1. **K6 / §3 MV: "condemns or dwells on the harm as a wrong" when a work mocks rather than condemns** (Dobie Gillis). Poppy rejecting Dobie for his father's genes is discrimination by birth (§6 "earned / given" → MV-esteem), but the comedy laughs at her belief. That leaves no MV (no condemnation) and no tension (her caution granted nothing), so the conflict disappears and only the account survives. The sheet needs a line for comic or ironic treatment: is mockery condemnation?

2. **AC-G1 for animals and souls** (Okja, I'm Not Jesus Mommy). §5 and the appendix frame G1 as "person or thing". Okja is never called a person, yet the work grants her standing as "someone" (friend, family) against "product". I coded G1 with pole_2 "person", but the pole value forces a word the work does not use. Suggest pole value `someone` or a note that "person" means "someone, not something" (as in the dignity row of §4). In *I'm Not Jesus Mommy*, "born without a soul" could be G1 (a shell) or G2 (not the same as Christ); the appendix's own note that G2 pole order is OPEN made `borne_out` there arbitrary.

3. **MV-belonging when the violator owes nothing** (Okja). Mirando takes Okja from Mija. The good harmed is belonging (attachment), so K6 gives MV-belonging, but the appendix's forms (betrayal, abandonment by those who owe the relation) do not fit a stranger breaking a bond. Say whether MV-belonging covers outsiders who sever a bond, or whether this harm goes elsewhere (welfare, possession).

4. **Victims for MV-received_order** (X-Files "Home"). Format and §8 require `victims` in every MV, but a taboo broken (incest) has no natural victim. I put the deformed baby. Allow `victims: []` for received_order, or say who counts.

5. **NV with a human hand** (La Bête Humaine). Hereditary mania makes Lantier kill in seizures. K3 ("a force without a will") fits the heredity, but the killer is a named agent. I coded NV with his victims; MV-welfare by Lantier is the alternative. §6 "NV / MV / MT" covers made threats but not a disease acting through a person. Add a test: harm done by a person in a fit caused by heredity or disease → NV unless the work condemns the person.

6. **NV `acts` when the disease is not a participant** (Marching Band, Good Fight). The fact codings often have no action for the disease itself (leukaemia). The format asks for "harming acts". I used `[]` or the transmit act. Say what to cite.

7. **MT sub-key for state weapons and deterrence** (Hawaii Five-O). The Army's doomsday germ ("necessary deterrent power" vs McGarrett's "You people frighten me") passes K1 and K5 as a one-scene debate, but M1 to M4 are no, M5 is no (kind B), and M7 offers circles or a count. "Our nation's security against everyone's lives" is neither cleanly. I chose MT-B1 with low confidence. A deterrence or arms case in §7 would help.

8. **"A threat never carried out carries nothing" (§3, "all" row) against "a made threat counts: its makers violate" (K6)** (Hawaii Five-O). The Army made the strain but never used it; Kline made it and tried to release it. The two rules pull against each other for makers whose threat is released by someone else. Say whether making the threat is enough.

9. **Tension or violation when the user's purpose is barely shown** (Never Let Me Go). §7 names *Never Let Me Go* as MT-C1, but by §6 "C1 / MV-dignity" the recipients' welfare has almost no weight in the dossier. I followed §7. When a §7 example conflicts with what the dossier shows, which wins?

10. **B3-waiting vs D1 for regulators** (Good Fight, the FDA age limit). §6 "B3 waiting" sends "an institution's procedure against persisters" to D1, which worked. But the D1 poles (others' security · my freedom, welfare…) fit badly when the "me" is a child whose lawyers persist on his behalf. Also, one participant (the trial doctor) bears both poles. Allow that explicitly, or note it.

11. **`centrality` in units and thin dossiers** (Stargate SG-1). With one or two sentences per unit, "launches and is staged again / climax / resolution" cannot be judged, so every coded unit conflict came out `central` by default. Give a default for thin units.

12. **When to code a thin unit at all** (Stargate SG-1: Covenant, Harcesis, Prototype, Insiders). The sheet has no rule for a unit described in one sentence with no stated harm or judgement. I coded only units where both the harm and the villain framing are stated. A minimum ("harm and condemnation stated in the dossier") would make coders agree.

13. **AC-H1 when no one argues and the test is the fact coder's inference** (Marching Band, La Bête Humaine). K2 says "argued or tested". Both works' ideas are marked built-to-test by the fact coder's own reading. A story that simply bears out heredity: is that a "test"? I coded both, but at different centralities, which shows the rule is loose. Also, the will pole in La Bête Humaine has no act (only Lantier's claim to be cured, from the synopsis).

14. **MV `outcome` with mixed endings** (Home, Good Fight, Eureka). Some violators die and others escape (Home); found liable but the appeal stalls for years (Good Fight); a confession with no stated amends (Eureka). The four values force a single reading. Say whose fate decides (the chief violator's?) and whether a confession counts as `redeemed`.

15. **`whose` lists** (Never Let Me Go MT-A2). There is no value for pupils in an institution's care. I used `kin`. And `whose` on an MV is listed as a `not_applicable` default but its values are not given for MV; I used the MT list.

16. **Plot facts reported inside critics' sentences** (Code of a Killer). §0 says readings carry nothing but plot facts count from any section. Jeffreys missing the school play and "Your dinner's in the dog" appear only in reviewers' complaints. I used them for a secondary MT-D3, but the line between "the critic says the scene exists" and "the critic's reading" should be stated.

## Smaller points

- §8 `mode` for MT-A1 when the received order has no bearer and the catastrophe alone speaks for it (I'm Not Jesus Mommy, Stargate Asgard): I used `implicit`, but implicit is defined as "the other only harmed but granted", which reads the other way round.
- `answer: tragic` vs `pole_1` with `remainder: yes` (Stargate Asgard): the line "bearers of both ruined" is clear, but whose ruin counts when one pole's bearer is a commentator (Daniel) is not.
- The format gives no slot for the AC `framing_disputed` choice. I set `yes` where characters argue the claim (Okja, Never Let Me Go, Dobie), but §8 defines it only as "the work itself stages the dispute".
