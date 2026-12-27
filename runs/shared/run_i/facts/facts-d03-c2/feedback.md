# Feedback, facts-d03-c2

## (a) Rules that were unclear

- **An illness as the cause of a plot of ordinary acts** (tt0479697: "He decides to die on duty so that Hyun-ji is paid"). S1 (c) admits one step from the diagnosis, and nearly the whole film is one step from it. I kept the attempts on himself, the search for the mother and the scheme of those who wait for the money.
- **A practice of the mind by someone who is no practitioner** (tt1281841: "brought him to a place with children where he is the cleverest; he grew calm"). §2.1 names professions; the settled stories count this one. I coded `care`, `mind_not_stated`.
- **A discovery by a clinician that is no practice** (tt1355627: "Velicity overhears Cyril on the phone with a buyer"). §5.4 says `not_applicable` for an inquiry "by someone who is no scientist or clinician"; for a clinician who only overhears, the validator asks for a `practice_status`. I set the field to `none`.
- **`practice_status` with an unnamed agent** (tt1355627, action 2: nobody is said to have given Cyril the drug). The sheet says that an unnamed person is a human agent; the validator warns that `not_stated` has none. I followed the sheet.
- **`use` or `care`** when patients come for a cure and are taken as subjects of a test (tt1355627: "perfect candidates for a controlled test"). "Would it be done without the study?" is not answered by the dossier.
- **`trait` of a made germ and of its release** (tt1281841). No value fits a microbe's harmfulness: `not_stated` on the making, `none` on the release and the injection.
- **Conjoined twins** (tt1281841): is `identical_twin` to be coded when the dossier never says "identical"? I coded it.

## (b) Values needed that the lists did not have

- Relation `genetic_grandparent_of` (tt1355627, Cyril and Larnell; the parent between them is not in the story). Entered as a proposal.
- No `technique_care` for intensive care not further described (tt13834006, Paola): `not_stated`.

## (c) Where the sheet did not decide, ranked

1. tt1281841, actions 23 and 27: the revenge killings are two or more steps from the made virus; admitted as ends of central participants (S1 d), with lesser victims merged in.
2. tt1355627, action 8: `use` over `care` for the test on the three friends.
3. tt13834006, action 13: one `use` with isolation and injection as its parts, `medical_research` only, although it is passed off as treatment.
4. tt0479697: how much of the insurance plot is on the medical thread, and no `conceal` coded because no sentence states it.
5. tt1281841, action 23: the agent (Hari) is implied; the dossier tells of a man handed the gun.
6. tt0488886, action 5: motive for refusing the operation, where the sources disagree.
7. tt13834006: Paola's possible death, suggested only by banners, not coded.

## (d) Units of series too thin to code

None: no series. tt0479697 is `coding_basis: thin` because no source tells the ending.

## (e) Minutes per work

The five works were read together and built in two batches, so only the total was measured: about 7 minutes from the end of reading to the last validation. The split below is an estimate.

| Work | Minutes (estimate) |
|---|---|
| tt0479697 | 1 |
| tt0488886 | 1 |
| tt1281841 | 2 |
| tt1355627 | 1.5 |
| tt13834006 | 1.5 |

Procedure note: all five dossiers were read before the first `central_conflict` was written, not one work at a time; every `central_conflict` was written before any coding and not changed since. The JSON files are built by the scripts in `scratch/`. In tt1355627 the `order` numbers skip 7.
