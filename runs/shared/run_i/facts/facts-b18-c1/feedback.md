# Feedback, facts-b18-c1

## (a) Rules that were unclear
- **An accident nobody caused that gives someone an ability** (tt4058012: "a lab accident sends a substance into his eyes [...] ash blows into his eyes. He then sees smells as colours"). §5.2 treats an accident as the unforeseen outcome of an intentional act; here no act has it as its outcome. Coded `care`, agent `none`, field `none`.
- **Treatment declined by someone else for an adult patient** (tt3363766: "The godmother refuses to let her die in a hospital bed and takes her home"). The slot asks for the consent the patient had given to the treatment. She did not want hospital, but nobody is shown asking her: `not_stated`.
- **Psychiatric ward "prepared"** (tt4058012). Between "plans never carried out: not coded" and a `confine` with success `stopped` or `unresolved`. Coded `unresolved`.
- **`use` plus `modify` when the experiment changes the subject** (tt4704918: sharks injected with a regeneration agent). The rule speaks of genes; the story shows a transformation by a made germ and names no gene. Both actions coded.
- **Vaccination that mutates people** (tt3570210: "Thousands of people lined up for vaccinations and paid the price"). "A treatment that harms" gives `care`; A2 gives `modify`. A2 was followed.
- **`practice_status` with agent `not_stated`**: the sheet says an unnamed person is a human agent, but the validator warns (tt3363766 action 1, tt4058012 action 24). The values were kept.
- **`practice_status` for an inquiry by someone who is no clinician**: the sheet says `not_applicable`, but the validator refuses it when the agent is a scientist outside their field (tt4058012 action 13, a search in an asylum's records). `not_stated` written.

## (b) Values needed that the lists did not have
- An act for retrieving or seizing an object that is not a being (the crystal of tt3570210): `use` fits badly, so it was left as evidence in other actions.
- A purpose for sharing someone's suffering or giving comfort (tt4660534): `relieve` and `bond` were used.
- No proposals were written in the files: the closest value was usable each time.

## (c) Places where the sheet did not decide, ranked
1. tt4058012, fields: the dossier and the enrichment list psychological acts (the session with Bazemint, the jury profiling), and the settled fields leave them out. Coded as `medical_research` only, with a doubt.
2. tt3570210, vaccination as `modify` or `care`.
3. tt4660534, infection through intercourse that both want: `accept` with a body harm, or `damage`.
4. tt4058012, the psychiatric ward that is only prepared.
5. tt4704918, the unnamed person who is bitten and stays behind (probably Palmer): an unnamed participant, so Palmer has no `story_end`.
6. tt3570210, Reinold: `transformation` rather than `death`, which is not stated.
7. tt3570210, whether the mutated dogs that bit Kelly are the dogs of the first tests: one population, with a doubt.
8. tt3363766 and tt4660534, how far the love and family stories follow from the illness (S1 c).

## (d) Units too thin to code
None: no work of this batch is in units.

## (e) Minutes per work
From the clock readings taken during the work, reading of the dossier included, reading of the sheets not included.
- tt3363766: about 1
- tt3570210: about 2
- tt4058012, tt4660534, tt4704918: about 3 together (their work overlapped, so they were not timed apart)

## Note on method
The files of the last four works were written with small scripts in `scratch/` (`build.py`, `w2.py` to `w5.py`), which only expand compact records into the format; the central conflicts were written first and kept. `scratch/check_quotes.py` found every quote of participants, actions and relations in the dossier or the enrichment, ignoring punctuation and source labels.
