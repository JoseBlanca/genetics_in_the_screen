# Feedback, facts-b07-c1

## (a) Rules that were unclear

1. **S1 (c) and an illness of the mind** (tt0275501, "Edwyn believes his mother directs the conspiracy; he stabs her to death"). The illness is an agentless `damage` with field `none` (§5.2), so what the ill person does because of it is two steps from any act of a field. Read strictly, the central killing of a story about a psychiatric patient is off the thread. I coded it, with a doubt.
2. **"Only a mention" and S1 (c)** (tt0251075, the base doctors remove the insect from Harry). The act answers an alien attack that itself follows from the evolution: two steps, so left out. The sheet does not say whether an act of a mention field that treats harm done by the thread's central being should come in.
3. **A natural germ used as a weapon by lay people** (tt0265198, blood of a plague victim "handed over to the villain in place of the cure"). §5.4 speaks of researchers who develop, hold or deploy it. Alexis is no researcher; I coded the use as `genetic`, following the settled stories.
4. **An antidote named in series with an engineered agent** (tt0183355, C5 and C6). The dialogue never says that C6 is genetic: ordinary medicine by the rule, but the hint is strong.
5. **An attack that makes its target evolve** (tt0251075, the napalm). By the key, A2 (`modify`) comes before A3 (`damage`), although the general means only to destroy; "name the act by the change in the patient" and "for `damage` the intention decides" pull apart.
6. **Social care as treatment** (tt0166593, "Treves asks the actress Mrs Kendal to meet Merrick ... to help him lead a normal life"). `care`, `medical`, `other`, or `accept` with field `none`: the sheet does not decide.
7. **Theft of a genetic product by a lay person**: `practice_status` is `not_applicable` by the sheet ("an inquiry, an exclusion or an attack by someone who is no scientist"), but the validator requires a value when the thief is named (tt0183355, action 4), so `not_stated`.
8. **An experimental vaccine given on a mass scale with no stated aim to learn** (tt0251075): field `medical_research` as settled, but no evidence for purpose `know`.

## (b) Values missing from the lists

- `consent`: nothing for samples taken from a dead or dying person (tt0183355, blood of patient zero); I used `no_one`.
- `agents`: no plain way to say "an illness, or a real conspiracy, left open" when one candidate is agentless (tt0275501).
- `technique_care`: nothing for social or moral support arranged by the doctor (tt0166593); I used `other`.

No `proposals` were entered: a listed value was close enough each time.

## (c) Where the sheet did not decide, ranked

1. Acts of a mentally ill person before any treatment: on the thread or not (tt0275501, action 8).
2. Scenes that may be hallucinations (tt0275501, the hospital rite): no rule for events whose reality is open. Left out, with a doubt.
3. Lay use of a natural germ as a weapon (tt0265198, action 13).
4. `modify` or `damage` for the napalm (tt0251075, action 12).
5. `care` or `accept` for Mrs Kendal's visits (tt0166593, action 10).
6. A death from one's own body and posture (tt0166593, action 14: agent `none`, or Merrick).

## (d) Units of series too thin to code

None: no work was coded in units.

## (e) Minutes per work

Clock times between the first file of one work and the next; the reading of a dossier falls partly in the previous work's time.

- tt0166593: about 2 (the start was not timed; reading the sheets not included)
- tt0183355: about 2
- tt0251075: about 1.5
- tt0265198: about 1.5
- tt0275501: about 1

All evidence quotes were compared by script with the dossiers and enrichments (source labels and punctuation ignored): all found.
