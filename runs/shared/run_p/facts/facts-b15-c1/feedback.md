# Feedback, facts-b15-c1

## (a) Rules that were unclear

- **Declined help and its purpose** (The Prototype, "Philip refuses to lift the lockdown, because beetles getting out could kill thousands"). The declined act keeps the purpose of what is declined (`heal`), so the refuser's own reason (the public's safety) has no slot.
- **Destroying a made thing that is also the project** (Seeds of Destruction, "it is injected into the taproot; a charge is set"). Killing the taproot is a `damage` of `nature_practice`, and it also ends Frame's project, a `halt` of `genetic`. I coded both; the sheet does not say how to divide one event.
- **Restoring nature by changing genes** (Seeds of Destruction, "sanitize the planet"). `nature_practice` includes making a place live again, but excludes changing genes. I coded `genetic` only.
- **Harm to plants by a natural plague** (Dos estaciones). `plant_experiment` for a remedy tried on sick plants: the rule about untested treatments is written for animals only. I coded `yes`, because the enrichment lists it as testing what works.
- **S1 (c) and (f) together** (The Prototype, the opening of the anomaly). (c) allows one step from an (a) or (b) action, not from an (f) one. I coded the opening, since it causes the attack.
- **Tracking an animal to rescue it** (Love in Wolf Creek). The enrichment calls it `nature_study`; the settled fields leave that out. I coded a `discover` in `nature_practice`.
- **A ruling that ends a plan of care** (Gorilla My Dreams, "denies guardianship"). "Declines the field's practice" could make it `nature_practice`; I coded `none`.
- **Two cases in one episode** (Gorilla My Dreams). An episode is one whole work, yet it tells two stories on different fields that never meet, so one `central_conflict` has to join both.

## (b) Values needed that the lists did not have

- `claim`: the moral status of a being, person or property (Gorilla My Dreams). Coded `group`; proposed as `moral_status`.

## (c) Places where the sheet did not decide, ranked

1. Seeds of Destruction: one event as both `damage` and `halt`.
2. Gorilla My Dreams: the claim of the personhood idea, and whether the events bear it out.
3. The Prototype: the refusal to open the building, as declined `care` or as `confine`.
4. Seeds of Destruction: whether the seeds were changed genetically before the story. The dossier states it; the enrichment says the review only "appears to have" it.
5. Love in Wolf Creek: `success` of the operation, when the wolf's recovery is not told.
6. Dos estaciones: the fire in the foreign company's fields. Only a reviewer hints at María, so it is not coded, and the ending is probably missing an act.

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

About 1 to 2 minutes each, and about 6 for the five together, from the clock at the start and at the end. The times overlap, because corrections to one work were made while another was being coded.

## Procedure

- Dos estaciones, Seeds of Destruction and Gorilla My Dreams each had one kind of validator error (a missing `stance`, `profession` or `defies`), fixed.
- The `central_conflict` of each work was written before its coding and not changed. For Dos estaciones, a first attempt to save the file was refused by the shell and the sentence was saved with small changes of wording, still before any coding.
- Every quote was checked by script against the dossier and the enrichment (`scratch/check_quotes.py`, which ignores source labels and quotation marks): all are literal.
