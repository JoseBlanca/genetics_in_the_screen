# Feedback, facts-b19-c1

## (a) Rules that were unclear

- **`practice_status` of amateurs.** §5.5 gives `not_applicable` to "an inquiry … by someone who is no scientist or clinician", but §2.1 counts amateurs as doing the study of nature. The validator accepts `not_applicable` on a `discover` by a child and rejects it on their `use`, `free`, `care` and `halt`, so one child's acts take different values. tt6284544 ("they … find a deep cave under the toadstools and see bones through the robot's camera"), tt7133280 ("He has a beetle in a jar from the folly").
- **`profession` of people who act on the field without studying.** With field `nature_study` on an act, the validator wants a profession of its agent, although §4.1 keeps the list for "whoever does the study of nature". I wrote `other` for a producer (tt5580688, the pheromone on the coat), a mayor (tt6284544, the blasting and the ruling) and two servant boys (tt7133280). These `other` values are not students of nature.
- **Field of orders, rulings and destruction by outsiders.** The mayor's announcement "that its flora and fauna will be protected" (tt6284544) is protection because of what a study found, done by nobody who studies.
- **Consent of an animal that is a person.** An animal studied is `not_applicable`, a person studied is asked. Link (tt6348138) reasons, speaks and bargains: I coded `agreed`.
- **A studied animal put to work.** Discovery's jump with the creature as navigator (tt5870994, "The creature is left weakened") is no longer study, so its harm does not reach `cost_to_animal`.
- **`substitute`.** The sheet does not say how to list whose identity is occupied (tt5580688, the family "have posed as the monster").
- **`by_heredity` with settled fields.** An exclusion for one's kind makes the act genetic, a field the settled list may lack (tt6348138, "Their Elder rejects Link as a country cousin").

## (b) Values needed and missing

- `claim`: nothing for what living nature is worth or how it may be treated, nor for human evolution. Used `practice` (tt5870994, tt6284544, tt6348138) and `group` (tt6348138). No `proposals` entry was written; these are for the editors to weigh.
- `profession`: nothing for a cryptozoologist (used `amateur_naturalist`) or a xenoanthropologist (`other`).

## (c) Where the sheet did not decide, ranked

1. How far the thread runs in an adventure or horror story whose premise is a search for an animal: which killings, captures and escapes count under S1 (c) and (f) (tt5580688, tt6348138).
2. An attack that may be the animal's or a human impostor's: `contested`, although S1 (f) speaks only of the animal (tt5580688).
3. Whether taking a part of an animal for a weapon is study (tt5870994, Landry's claw).
4. `defends_nature` when the one defended is the last of its kind and also a person and a friend (tt6348138: `no`).
5. `regime` when the central search is secret but the science beside it is open (tt6284544: `clandestine`).

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

Not measured per work. The five took about 7 minutes in all (14:26 to 14:33), and the last four were expanded and validated together; an even share is about 1.5 minutes each.

## Notes on the procedure

- Each `central_conflict` was written after reading that work's files and before coding it, and was not changed.
- The codings were written in shorthand (`scratch/*.body.json`) and expanded with `jq`. The corrections of the last validation of tt6284544 and tt7133280 are only in the final files, not in the shorthand. `scratch/build.sh` and `scratch/expand.jq` were not used in the end.
