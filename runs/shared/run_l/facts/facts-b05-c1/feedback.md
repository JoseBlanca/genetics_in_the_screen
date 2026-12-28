# Feedback, facts-b05-c1

## (a) Rules that were unclear
- **A corpse as the subject of an experiment** (tt0831887: "the Octopus first tested it on Colt's dead body, reviving him"). §5.1 A3 makes bringing back a dead person as themselves a `care`; §5.2 makes an experiment a `use`, plus a `modify` when it changes the genes. I coded `use` + `modify`. Consent of a dead subject is not covered: I wrote `no_one`.
- **A treatment or experiment coded as `use` + `modify`**: the sheet does not say which of the two carries the outcomes. I put them on the `modify`.
- **A faked infection with a made germ** (tt0678057: "makes him believe he has been infected with the same strain"). A `conceal` is genetic when it falsifies a genetic fact; whether being infected by an engineered virus is one is not said. I wrote field `none`; the enrichment lists the story as genetic.
- **An act whose performer the sources disagree about** (tt0912597: the dossier says that Nikaido created the virus, the enrichment that who made it is "not clearly stated"). I followed the enrichment.
- **`practice_status` of harm done with a made germ, or with a device** (tt0678057 action 7, tt0912597 actions 4, 11, 13, tt10324122 action 11): the sheet says an attack by someone who is no scientist carries out no practice, and the validator asks for a value on every act of the field. I wrote `not_stated`.
- **"The series" in the enrichment of an episode** (tt0796678): it is context and not evidence, so Danny's origin (`altered`) could not be coded and is `not_stated`.

## (b) Values needed that the lists did not have
- An act for stealing or seizing a thing (the device in tt10324122, the severed finger in tt0831887): `use` was the nearest.
- An act for training adolescents in a power they have inherited (tt10324122): `raise` was the nearest.
- No `proposals` entry was written: the nearest values were usable.

## (c) Where the sheet did not decide, ranked
1. tt0831887, actions 3-4: experiment on a corpse, `care` or `use` + `modify`.
2. tt0912597, action 3: who made the virus.
3. tt0678057, action 7: a killing or an accident in the struggle.
4. tt0678057, action 13: field of the faked infection.
5. tt0912597, action 1: L's death, caused by his own earlier act, coded there with a later outcome.
6. tt0796678, action 15: the perfect clone dissolves with no stated cause; no `halt` was coded because the project is not said to end.
7. tt10324122, action 13: turning a DNA-targeting device on one man, genetic or not.

## (d) Units too thin to code
None: no work was coded in units.

## (e) Minutes per work (from the clock)
| Work | Minutes |
|---|---|
| tt0678057 | about 2, corrections included |
| tt0796678 | about 2 |
| tt0831887 | about 1.5 |
| tt0912597 | about 2 |
| tt10324122 | about 1.5 |

## Validator
0 errors in the 5 files. One warning left as it is: tt0796678 action 2, Dani's instability is coded as `harm` because the story shows her suffering it ("so he can save me").

The validator's defaults were used for the slots left out. The `scratch/` folder was not needed.
