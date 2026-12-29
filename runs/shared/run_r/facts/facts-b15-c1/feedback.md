# Feedback, facts-b15-c1

## (a) Rules that were unclear

- **Therapist in a psychiatric setting, profession not stated** (tt15825188, tt27199947). The settled fields give `psychiatric` only, while both dossiers file the therapy under "mind, profession not stated". I followed the settled fields and gave the therapists `therapist_not_stated`, so field and profession do not match. In tt27199947 not even an institution points to psychiatry, only an offered prescription.
- **Shock or drugs with no purpose stated** (tt15825188, "stripped and given shock treatment"; tt2243399, "both are given shock treatment"). §5.2 separates `care` from `damage` by the aim, and the dossiers give none. I coded `care` unless the shock is given for misbehaving (tt2243399, action 5: `damage`).
- **Confessions made in therapy** (tt15825188, actions 4 and 9). Is the patient's telling an act of the field? The appendix has "the telling a `reveal` by the boy", with no field. I coded `none`.
- **A conception that fails** (tt15825188, action 17). `create` needs a product, and none exists. I coded `create`, `failed`, with the woman as `source`.
- **`practice_status` when the agent is `not_stated`** (tt15825188, action 1). The sheet says an unnamed person is a human agent; the validator warns as if there were none. I left the warning.
- **A field that is only a mention, but causes the main thread** (tt2069189, action 1, the government study). Coded by S1 (c) under `mind_not_stated`.
- **How far S1 (c) reaches in a thriller** (tt2069189, the shooting of Charlie; tt2208020, the siege of the hospital). I coded the first, because Lloyd ties it to the refused commitment, and left out the second.

## (b) Values missing from the lists

- A `purpose` for sexual gratification or abuse (tt2243399, action 9): left `not_stated`.
- An act for turning a treatment against the patient's sanity (tt27199947, action 1): `damage` with `talking_therapy` serves, but does not show that it was presented as care. Only `consent: deceived` does.
- No formal `proposals` entry was made.

## (c) Where the sheet did not decide, ranked

1. tt27199947, action 1: `damage` or `care` with a harm. The motive is known only from an accusation that the arrest supports.
2. tt15825188, actions 3 and 11: whether the therapy harmed Mads, when the truth of the memories is left open.
3. tt2243399, action 9: the doctor's pill, where the abuse is only implied by one source.
4. tt2208020: whether an upbringing outside psychiatry (action 3) and the bombers' plot are on the thread.
5. tt2069189, action 4: a commitment refused by a court, coded as a `confine` stopped.

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

The works were read together and coded in one pass, so there is no separate time for each. By the clock, reading, coding and validating all five took about 6 minutes, a little over 1 minute per work.

The JSON files were written by the scripts in `scratch/` (`lib.py`, `w1.py` to `w5.py`), which also check that every quote is verbatim in the dossier or the enrichment. In tt27199947 the `order` numbers skip 2 and 7.
