# Feedback, facts-b08-c1

## (a) Rules that were unclear

- **Defending nature, the field of the act** (§2.1, §5.4). tt0282120: Eliza turns the herd "as an elephant had shown her"; she is an amateur only "in a loose sense". Coded `nature_study` and `defends_nature: yes`. tt0302739: "Malone and Agnes release the ape-men": coded `none`. The sheet does not say when a defence by someone who takes part in a study, but is not its scientist, is an act of the field.
- **`defends_nature` with one free wild animal.** tt0278089: Rassic forbids the scout leader "to touch a scale", but wants the specimen for his Institute. The rule covers one captive or tame animal, not one wild one wanted for study. Coded `no`.
- **A study that is only claimed.** tt0282120: the poachers "say they are studying endangered wildlife". Coded `conceal`, `nature_study`; it could be `none`.
- **`realism` of `nature_study` when the animal is invented.** Is the act judged (tracking, filming: `real`) or the thing studied? tt0293346 is coded `real`, tt0302739 and tt0278089 (living dinosaurs) `impossible`. These three need one rule.
- **`cost_to_animal` for an animal killed for another reason and then dissected.** tt0293346: "killed; refrigerated about 48 hours and autopsied". The rule speaks of "remains found dead"; coded `not_applicable`.
- **`practice_status` in `nature_study` for a lay person.** §5.5 gives `not_applicable` for an inquiry by someone who is no scientist, but the validator asks for a value on a `care` of the field by the same person (tt0282120, action 12).
- **Mentions that end a character's story.** tt0282123: the grandfather's leukemia, his refusal of a doctor and his death matter to the film, but `medical` is only a mention and they touch no thread. Left out by S1.
- **Holding a future subject** (tt0278089: a woman "whom he means to use as a subject"): `use` or `confine`.

## (b) Values needed that the lists did not have

- No value for a cryptozoologist or for a nature filmmaker in `profession`; `student` and `other` used.
- No act for setting a theory out without supporting it (tt0293346, the narrator's list of origins): `argue` needs `for` or `against`. No `proposals` entry written, as `stance: for` was the closest value.

## (c) The most important places where the sheet did not decide, ranked

1. tt0293346: the chupacabra's `origin`. The laboratory is one theory among several, backed by a bar code that nobody explains. Coded `contested`, with no `create`.
2. tt0302739: the final hoax as a `conceal` and also a `halt` of the study and exhibition.
3. tt0282123: Adam's wish to study Vicky's telepathy: `nature_study` (the aim is dolphin communication) or `psychological`.
4. tt0282123: Vicky's `genetic_status`: `trait_variant` rests on one remark by her grandfather.
5. tt0278089: who gets the injections (the held woman, Mrs Laforet or both), and whether the "six children with claws" are a `transmit`.
6. The `realism` of `nature_study` (above).

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

From the clock at each validator run; the start of the first work was not recorded, and the last two were coded together.

| Work | Minutes, about |
|---|---|
| tt0278089 | not measured |
| tt0282120 | 1 |
| tt0282123 | 2 |
| tt0293346 | 1 |
| tt0302739 | 1 |

## Checks

- Validator: 5 files, 0 errors, 0 warnings.
- All 218 evidence quotes were found in the dossier or the enrichment, ignoring source labels, case and punctuation (`scratch/quotes.py`).
- The JSON files are written by `scratch/w1.py` to `w5.py` with `scratch/lib.py`; `central_conflict` is kept as first written.
- For tt0282120 to tt0302739 the dossier was read before the previous work was finally validated; each `central_conflict` was still written before that work was coded.
