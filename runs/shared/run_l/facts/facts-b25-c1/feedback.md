# Feedback, facts-b25-c1

Work: tt1258189, Survivors (6 units, 83 actions).

## (a) Rules that were unclear

- **A made germ in a unit whose settled fields are only medical** (1.1 the epidemic; 2.5 Sarah's quarantine). §5.4 makes the spread of a made pathogen genetic, but the validator rejects a field that the unit leaves out. §2.1 ("takes the settled field its thread is on") would make the virus's killing a `medical` act, which it is not. Coded `field: none`, as the illness itself (§5.2). The same virus is `genetic` in "The laboratory".
- **Medical acts inside "The laboratory"** (Whitaker quarantines his wife; he lives on stolen antiserum). They are medical, and the unit has only genetic and medical_research. Coded `medical_research` by §2.1.
- **The project that a germ ends** (2.5, "The virus finally broke through their defences."). `halt` is worded for someone ending a project. Coded with the virus as agent, `nonvolitional`.
- **A trial in which the subject is infected with a made virus** (1.3, 2.6). The sheet has one `use` for an experiment on people, and says that harming with a made pathogen is genetic. Coded as one `use`, both fields, technique `biologic`, although the vaccine is ordinary medicine.
- **A doctor asked to end a life who cannot** (2.4). The sheet covers declined treatment, not a declined mercy killing. Coded `damage`, `relieve`, `stopped`.
- **`practice_status` of lay acts of a field** (Kate's father, Willis's and John's seizing of a doctor). The sheet gives `not_applicable` when they carry out no practice, but the validator asks for a value on every act of a field. Coded `established` for lay isolation, `not_stated` for doctoring by force.

## (b) Values that the lists did not have

- `technique_care`: setting a bone; giving a germ on purpose. Both are `other`.
- `technique_care`: ending a human patient's life (`putting_down` reads as for animals). Coded `other`.

No proposal was entered: `other` holds them.

## (c) Where the sheet did not decide, most important first

1. The field of a made germ's spread in units with no genetic field.
2. Whether Peter's inherited resistance is a `transmit`: only the encyclopedia says "inherited"; the dialogue says that he is like his mother.
3. Captives held for a test that is not told to have taken place: `confine`, not `use`.
4. The release: whether the test in China was on people (`experimental`), which is not stated.
5. Sarah's saying that Bob is dead: `conceal`, though she may have believed it.
6. John's assessment by Anya was left out: psychiatric is only a mention, and the act does not follow from an act of medicine.

## (d) Units too thin to code

None. "Bob's broken leg" has only 4 actions. Not in any settled unit, and left out: Darren (1.6), Garland (1.4, no dossier), Al's revival (2.1). The intruder at the laboratory (1.2) was left out too: what was done to him is not told.

"The laboratory" has 44 actions against a target of about 30 for two seasons; most are protected (acts of the makers, ends of stories, reveals of origin).

## (e) Minutes

About 4 minutes from the conflict sentences to the clean validation; the reading before that was not timed.
