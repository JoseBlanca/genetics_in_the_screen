# Feedback, facts-b11-c1

## (a) Rules that were unclear

- **Gene therapy: `modify` or `care`** (tt11580602, action 5: "The sisters inject an experimental CRISPR treatment through the brain stem"). By the key A2 comes before A3, so it is `modify`; but §5.2 and the examples code a gene therapy refused as `care`. The same treatment changes act depending on whether it is given or declined. Coded `modify`.
- **`practice_status` with an unnamed agent** (tt11580602, actions 12 and 17; tt1185952, action 11; tt1189076, action 1). §5.5 says "an unnamed person is a human agent", but the validator warns that `agents: not_stated` is an act with no human agent. I followed the sheet, so these four warnings remain on purpose.
- **Outcome of a disease inherited and suffered** (tt11580602, action 2: "Both sisters have Huntington's"). The validator warns on `harm`; the sheet allows it when "shown suffered". Kept: 2 warnings.
- **`practice_status` of an inquiry or attack by someone called "Dr." who does no clinical work** (tt1174954, Curtis's bomb). The exemption is for people who are "no scientist or clinician", so his being called a doctor makes the slot compulsory for a bombing.
- **Consent when a guardian declines** (tt1189076, actions 2, 8, 11: "She refuses to see a doctor"). The rule covers the patient declining and "someone else" declining, not the guardian as decliner. Coded `not_applicable`.
- **Does a lay person who treats someone become a `clinician`?** (tt10935378, Edith, a plant expert; tt11580602, the Pham twins; tt1185952, the janitor who gives his son pills). Coded `clinician`/`other` for the first two, `lay` for the janitor.
- **Experimental drug given outside the study** (tt1185952, action 3): the enrichment lists it under `medical_research` too; by §5.5 (no `know`) it is `medical` only.

## (b) Values needed and missing

- A `profession` for a researcher without medical training who treats or operates; `other` hides them among dentists and technicians.
- A technique for treatments that are an injection of a gene therapy: `technique_care: other` was used (tt11580602).
- An `act` for theft or destruction of samples that is neither `use` nor `halt` (tt1174954, vaccine trucks blown up; coded `halt`).
- An idea claim about consent (being treated against one's will; tt10935378, Sammy: "How dare you steal my death from me?"); coded under `natural_order`.

No `proposals` were entered: a close value existed each time.

## (c) Where the sheet did not decide, ranked

1. `modify` or `care` for a gene therapy given to treat (tt11580602).
2. Whether an experiment said only to have a "human subject" needs the extra `modify` when no injection is told (tt11580602, action 6).
3. A person rebuilt from other people's parts while alive: `natural`, as a transplant, or `assembled` (tt10935378).
4. An attack by a mutated man who seeks his sister as a mate because of their blood: `use` with `by_heredity: yes`, or `damage` (tt1174954, action 21).
5. An act stated by one character and denied by another (Auerbach calling off the study; tt1185952, action 4).
6. A child with wings and no stated cause when genetics is not a settled field: `genetic_status: none` (tt1189076).

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

Wall-clock, from the times printed between works.

| Work | Minutes | Actions |
|---|---|---|
| tt10935378 | 2 (with reading the sheets) | 13 |
| tt11580602 | 2 | 18 |
| tt1174954 | 2 | 28 |
| tt1185952 | 1 | 13 |
| tt1189076 | 1 | 13 |

Over target: tt11580602 (18, target 10) and tt1174954 (28, target 15); the reason is in each file's doubts.
