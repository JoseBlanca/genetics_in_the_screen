# Feedback, warnings-b12-c1

## Where the sheet was unclear or forced a choice

- **A9 outside genetics (tt1270096).** The sheet says the codes that name genetics are only for the
  `genetic` field. A serum that gives a dangerous power, in a work whose field is `medical_research`,
  is A9 in everything but the field, so it went under `other`. W2 counts a serum with no genetic terms
  as genetics, but `genetic` is not among this work's fields. Another coder may well use A9.
- **An accusation the story denies (tt12280196).** W3 says a loss proper care could not prevent is not
  a harm; `stance: rejected` exists for a danger shown to be unfounded. I entered E1 as `voiced` and
  `rejected`. The sheet does not say which rule wins.
- **Hostility to those who treat (tt12280196).** D3 speaks of scientists and science. It is not said
  whether it covers a patient's revenge on one carer; I used `other`.
- **Breach of confidentiality (tt1274586).** E4 speaks of deceiving patients or abusing their trust. I
  read a doctor passing on records against the patient's wish as abuse of trust.
- **Sufferers of a mass-sold treatment (tt12876244).** "The largest that fits" gives `population`;
  "a patient is `subjects`" gives `subjects`. I chose `population`.
- **B5 and A6 together (tt1353097).** The rule for a trial that also injures gives both, but the injury
  here is deliberate infection, not a flaw of the untested vaccine, which sits uneasily with
  "one harm, one entry".
- **`genetic` for a natural germ (tt1353097).** The field is settled as central, but no act on genes or
  heredity is found, so `framing` is `not_genetic` in all three entries.

## Dangers under `other`

- tt12280196: People will take revenge on those who care for them for a loss that care could not prevent.
- tt1270096: Scientific experiments on the body will give people powers too dangerous for others.

## Minutes per work

The five works were read and coded together, so there is no separate time for each. From the listing of
the folder (17:04:22) to the clean check (17:05:39) it took about 1.3 minutes, under 0.3 per work on average.

## Note on the reading

The fact codings of tt1274586, tt12876244 and tt1353097 were read through a compact printout
(`scratch/compact.py`), which leaves out some of their fields; the other two were read whole.
