# Feedback: facts-b10-c1

## (a) Rules that were unclear
- **`practice_status` of an attack** (tt2033947, actions 5 and 13; tt2128312, action 6; tt22769820, action 8). Sheet §5.5 gives `not_applicable` to "an exclusion or an attack by someone who is no scientist or clinician"; the validator refuses it on an act that has a field. I followed the validator: `new` or `unheard_of` for the releases, `not_stated` for the arrest.
- **"No human agent" when the agents are aliens** (tt22769820: scientists of Colu, the Dark Circle). The validator treats an alien scientist as no human agent; I wrote `not_applicable` on actions 1, 2 and 13, so a cloning practice has no status.
- **A practice ended by a release** (tt2128312, "The sample's still reactive! The viruses! Clear the room!"). One shooting ends the project and frees the virus. §5.1 takes the first yes (`free`), procedure step 2 asks for a separate `halt`; I coded both.
- **A germ that deforms its host** (tt2302966, "deformed into a hunchback"). A2 opposes "transforms its host" (`modify`) to "only sickens or kills" (`damage`); a disfiguring disease is between them. Coded `damage`.
- **Harm by a swapped medicine, done by someone who is no doctor** (tt2302966, the "rabies vaccine"). §2.1 names only the false prescription. Coded `medical`.
- **Fields left out of the settled list** (tt23137390). The enrichment lists `reproductive` and `medical_research` stories; the settled fields are only genetic and medical. The impregnations are coded `genetic`, so their reproductive and experimental sides show only in `experimental` and the `carrier` role.

## (b) Values needed that the lists did not have
- None that called for a proposal. The nearest: no `technique` for a being made from a relic's or a dead person's DNA by an unstated method (tt23137390: `not_stated`).

## (c) Where the sheet did not decide, ranked
1. tt23137390: is the child from the relic's DNA a clone? The word is never used. Coded technique `not_stated`, origin `assisted`, status `lineage`; the alternative (`cloning`, `cloned`, `clone`) changes several slots.
2. tt22769820: who made the clones. The teacher says scientists of Colu, Brainiac says the Circle. One `create` with both as agents.
3. tt2302966: whether the virus was made. Only Wikipedia says "engineered". Coded as a `create`, agent `not_stated`.
4. tt22769820: the clones' bodies taken for a new body: `use`, `genetic` with technique `none`; the list of genetic actions names only a `use` taking material for its genes.
5. tt2128312: whether the virus or the creatures killed the rest of the staff.
6. tt2033947: who altered the strain, and the order of the undated events.

## (d) Units too thin to code
None: no work of this batch is coded in units.

## (e) Minutes per work
Approximate, from the clock times printed between steps; the reading of the next work overlaps the fixing of the one before.

| Work | Minutes |
|---|---|
| tt2033947 | 2 |
| tt2128312 | 1 |
| tt22769820 | 1 |
| tt2302966 | 1 |
| tt23137390 | 1 |

The quotes were compared by script with each dossier and its enrichment (source labels and punctuation ignored): all are found there.
The one warning left (tt2302966, action 1) is kept: the agent is an unnamed person, which the sheet counts as human.
