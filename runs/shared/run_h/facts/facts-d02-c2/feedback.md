# Feedback: facts-d02-c2

## (a) Rules that were unclear

- **Cure of a made mutation: `modify` or `care`** (tt0719102, "Donatello injects the serum. Quarry becomes human"). The key gives `modify` (A2 comes first), but the sheet's examples give `care` {biologic} for a genetic remedy. Coded `modify`, purpose `heal`.
- **`practice_status` and non-human agents** (tt0719102, Donatello finds and makes the cure). "Acts with no human agent" excludes a talking turtle who does all the science. Followed to the letter (`not_applicable`), and the fact that nobody had the cure before is lost. In tt0719102 the same treatment takes a value in actions 8 and 9 only because Sydney is a co-agent.
- **An act of a field the settled fields leave out** (tt0809076, "releases the Matrix's energy … eradicates the plague"). §2.1 sends it to the settled field with trait `none`; §5.4 says a cure against a germ is judged by itself. Coded field `none`, as an act of an artefact.
- **A natural germ used as a weapon, only found and not developed** (tt0809076, "the spores were found to induce hate"). The sheet asks for a `create` for its development; there is none here. Coded `discover`, `use`, `free`.
- **Posing as a doctor** (tt1045772, "telephoned the corrections department as a doctor"; tt1274586, "As 'Dr. Cornel', Lake is driven to Banir"). Is a `substitute` that carries out no practice an act of the field, and what is its `practice_status`? The validator requires a value once a field is given.
- **Knowledge taken by force** (tt0621593, "Malinovsky wants the drug, including the information that is only in Dorner's head"). Coded as `confine` plus a `reveal` with the captor as instigator; `use` of the researcher was as defensible.
- **`backstory` in a film told from a frame** (tt1045772, "from what he calls his deathbed"). By the letter nearly everything is before the first scene. Coded `yes` only for Jimmy's illness.
- **A treatment of an illness that is faked** (tt1045772, "He lies in the infirmary for months"): what `success` means there.

## (b) Values needed that the lists did not have

- No strict need, so no `proposals`. Near gaps: `technique_care` has no value for a transfusion (`other` used, tt1274586) and none for faking an illness (`none`, tt1045772).

## (c) Where the sheet did not decide, ranked

1. `modify` or `care` for undoing a mutation (tt0719102): it changes three central actions.
2. The field of a plague's end when the settled fields leave out medicine (tt0809076).
3. Which acts of a `mention` field enter through S1 (c): the hereditary trail to Banir was coded, the therapist's session and Cornel's grant were not (tt1274586).
4. `overridden` or `no_one` for transformed people who do not recognise their friends but are said not to want the cure (tt0719102).
5. The agent when hired men kill and the principal's order is only implied (tt0621593: Malinovsky coded).
6. Impostor doctors (above).

## (d) Units of series too thin to code

None: no work was coded in units.

## (e) Minutes per work

Clock time, from the times printed at each validation; it includes writing the coding and excludes nothing else.

| Work | Minutes |
|---|---|
| tt0621593 | about 2 (with the sheets) |
| tt0719102 | about 1 |
| tt0809076 | about 1 |
| tt1045772 | about 1 |
| tt1274586 | about 2 (with corrections to earlier works) |

The one warning left (tt1274586, action 1: an outcome with valence `harm` on a product) is kept: Banir is shown ailing from the inherited disease.

Quotes were checked by script (`scratch/quotes.py`) against the dossier and the enrichment, source labels ignored.
