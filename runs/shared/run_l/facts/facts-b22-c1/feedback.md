# Feedback, facts-b22-c1 (tt1043813, Titans)

## (a) Rules that were unclear
- **`practice_status` of a `halt` or an attack by someone who is no scientist or clinician.** The sheet (§5.5) says `not_applicable`; the validator refuses it on an act of a field with a human agent (Dominic destroys the laboratory, the Titans destroy Crane's plant, the surgical team is murdered, Mercy is stopped). I wrote how established the ended practice is, or `not_stated`. It accepted `not_applicable` where the agent is an alien (Kory burns the asylum).
- **A cure that changes the genome (S1E4, "the cure I administered had unforeseen side effects").** The key puts `modify` first; the hard case "a treatment that harms" and gene therapy point both ways when the change was not intended. I coded `modify`, purpose `heal`.
- **Brain surgery on a captive to control him (S2E11-12).** It is an experiment on a healthy person, which the dossier lists as psychiatric and medical_research; the sheet forbids both together. Coded psychiatric only.
- **A drug that was researched, then used as a weapon on a city (S3E8, S3E13).** Not said when it leaves `medical_research`. I kept the field for the water supply and dropped it for the bombs.
- **Later episodes that rewrite the backstory (S4E9 against S1E4).** I followed the later account, with `revealed_late`.
- **An echo or vision of past events (S4E9).** Coded once, where the events happened.

## (b) Values missing from the lists
- An act for one mind taking over another's body or will (Jericho enters Slade): coded `use`; proposal written.

## (c) Where the sheet did not decide, ranked
1. Settled storylines that drive an episode but are not among the settled units (Hank's concussions, S1E9; the Ebola strain, S3E1; Justin and Kory; Jason's therapy, coded inside "Crane"). The prompt's two lists do not match.
2. `modify` or `care` for a cure with an unintended genetic change.
3. Whether powers inherited from an unexplained "bio-enhancement" are genetic (Slade, Jericho, Rose): genes are never named. Coded `transmit`, and the enhancement also as `modify`.
4. Which field a false medical "fix" belongs to (Conner put in stasis, S2E10): coded medical_research.
5. Whether recruiting or using someone for an inherited power is `by_heredity` (Dick and Jericho, Slade and Rose): coded yes.

## (d) Units too thin to code
None. The shortest, S4 Ep 12 "Titans Forever", has four actions, one of them the act of the field.
"Conner and Cadmus" (32 actions) and "Crane" (21) are over the target of 15 per season.

## (e) Minutes
About 10 minutes, reading included (measured from the first file listing to the last validation).
