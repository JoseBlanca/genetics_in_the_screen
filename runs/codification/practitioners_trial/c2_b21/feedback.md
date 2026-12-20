# Feedback, coder c2_b21

Work: tt0374455 (Stargate Atlantis), 20 people, 32 person-unit records. About 75 minutes, most of it reading the 31 episode dossiers.

## Unclear or overlapping traits

- **`capacity` for subjects.** Several people on the list are mostly *subjects* of genetic work: Ellia injects herself, McKay is the first patient of the gene therapy and the subject of the Tao device, and Sheppard is infected (Conversion), tests the phage and has blood taken. The sheet makes me choose `other`, or code a scientist "by profession", and that hides their real role. I propose a `subject` value (see `proposals`).
- **`capacity` for officers who argue for the work.** Sheppard argues for the retrovirus as a weapon and for gene therapy as a trade good. I coded him `authority`. But it is not clear whether "argues for" falls under `authority` ("orders, funds or runs") or under `other`.
- **`attitude_to_own_work` for people with no work of their own.** Subjects, and scientists who do no genetic work (McKay, Jackson), have no "own genetic work". I left it `not_shown`. A rule saying whether attitude can be about work done *to* them, or work they back, would help (Sheppard's "We had to try").
- **`overreach` against `attitude`/`method`.** If a person dismisses a warning about the trial ("I stand by the data. It will work."), that is `overreaching`. But the same line is also evidence of commitment and of method. Keller's and Todd's cases turned on this.
- **`remorse`/`redemption` when the harm is slight or not the work's.** Examples: Beckett's "I feel terrible" over the stuck shield, McKay's apologies for rudeness, and Sheppard's apology for what he did while mutating. It is not clear whether harm that does not come from the genetic work counts.
- **`fate` for a person who is only mentioned in a unit.** The original Beckett is absent from the hybrids arc; his death is only reported there. Saying when to use `not_shown` rather than a reported fate would help.
- **`fate_as` for `mixed`.** The sheet defines `punishment` for a downfall and `reward` for a success. For `mixed` it does not say which way to go (Todd loses his crew but is restored).
- **Series-level characterisations.** The enrichment's fan-wiki traits (Beckett "warm", "close to his mother") are about the person, not one unit. I applied them in every unit where he appears. A rule on this would make coders consistent.

## Minutes per work

- tt0374455: ~75
