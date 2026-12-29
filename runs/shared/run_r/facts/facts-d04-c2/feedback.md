# Feedback, facts-d04-c2

## (a) Rules that were unclear
- **Profession when the settled field names one and the dossier does not** (tt27199947, "which profession is not stated"; settled field `psychiatric`). §2.1 lets the settled field stand; §4.1 has `therapist_not_stated`. I kept the field and coded the trait as the dossier states it. In tt5877196 both professions are named, and I followed the settled field.
- **A treatment given to harm** (tt27199947, therapy used to make a patient doubt her sanity). §5.2 speaks of punishing, subduing or being rid of the person, not of robbing them. I extended it: `damage`, field `psychiatric`.
- **Forced drugging that the hospital calls treatment** (tt4459156, "staff hold her, inject her and lock her in a room"). `care` with harm and `damage` with purpose `control` both fit.
- **Voluntary or requested admission** (tt3089978, "he has her admitted, under the doctor Ebba Larsen"). The key puts `care` before `confine`, while "an assessment" says that the commitment is a `confine`.
- **An act of a field that is only a mention, told inside an act of the driving field** (tt3089978, "And she got that from her father, who is also depressive."). I gave the one `reveal` both fields.
- **`practice_status` with an unnamed agent**: the validator warns when `agents` is `not_stated` ("no human agent"), but §5.5 says that an unnamed person is a human agent. I left the two warnings (tt3089978 action 2, tt4459156 action 6).
- **A plot fact stated only by a reviewer** (tt4459156, "the reviewer says she was killed by the medication she had been forced to take"). G4 excludes a critic's reading; this looks like a report of the plot. I coded the death with agent `none`, caused by the drugging.

## (b) Values missing from the lists
- `claim`: nothing for "this illness comes from the mind, or from the environment" (tt5877196). I used a `knowledge` participant.
- `purpose`: nothing for making someone doubt their sanity; `acquire` covers only the end.
- `technique_care`: nothing for ending a pregnancy (tt6050396); I wrote `not_stated`.

No `proposals` entries were needed: each time a listed value or a `knowledge` participant served.

## (c) Where the sheet did not decide, ranked
1. `damage` or `care` for forced psychiatric medication (tt4459156, action 2).
2. Who causes a death that follows from past treatment: the illness, the treatment or the doctors (tt4459156, action 18).
3. Agency of a killing done in psychosis (tt3089978, action 8): `intentional` or `contested`.
4. Consent to tests by someone whose housing depends on them (tt5877196, action 2): `coerced` or `agreed`.
5. `regime` when an ordinary practice is misused in secret (tt27199947): `clandestine` or `normalised`.
6. How a therapist's giving up a patient for love is coded (tt6050396, action 10): I used `care`, `stopped`.

## (d) Units too thin to code
None: no work is in units. tt5877196 is `coding_basis: thin` because its ending is not stated.

## (e) Minutes per work
The works were read and coded in one pass, not timed separately. From the first clock reading (10:15:55, after the sheet and the first dossier were read) to the first validation (10:20:24) the five took about 4.5 minutes, so about 1 minute each; this is an average, not a measurement per work.

The dossiers of tt5877196 and tt6050396 were read together before either was coded. Each `central_conflict` was written before the coding of its work and has not been changed.
