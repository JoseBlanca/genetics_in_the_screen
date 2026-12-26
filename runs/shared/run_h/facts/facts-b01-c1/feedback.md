# Feedback, facts-b01-c1

## (a) Rules that were unclear
- **Psychology and medical_research in one experiment** (tt0062193). §2.1 says psychology is never also `medical_research`, but the settled fields give `medical_research: mention` for the very experiments that are `psychological` ("The same experiments are on the mind and memory"). I coded them `psychological` only, so no action carries `medical_research`.
- **Exhibiting a person for an inborn condition** (tt0057006, "He presents her to the paying public as an ape woman he captured in Africa"). `by_heredity: yes` makes it genetic, while S1 (b) narrows acts done to a natural inborn kind. Coded genetic, technique `none`.
- **`practice_status` of a genetic act by a lay person** (tt0057006, the showman). §5.5 says an exclusion or attack by someone who is no scientist or clinician takes `not_applicable`; the validator rejects that on these acts, so they carry `not_stated`.
- **`practice_status` when the practitioners are not human** (tt0063442). The sheet says "acts with no human agent: `not_applicable`", but the apes are the society's surgeons and psychologists. I kept values; the validator warns on 6 actions.
- **`animal_experiment` when humans are the society's animals** (tt0063442, "they are legally without rights under Ape Law"). Coded `yes`, by the story's view, as `veterinary` is.
- **A corpse as subject** (tt0049363, tt0057006). No rule for `consent` (`no_one`, `not_applicable` or the family as `proxy`) nor for whether embalming and keeping a body is `medical_research`.
- **`altered` without genetics** (tt0049363). "A transformation by a serum" is `altered` even with no genes named, but the settled fields have no `genetic`. Benton stays `natural`.

## (b) Values needed and not in the lists
- An act whose nature the story leaves disputed (Landon's operation: treatment or removal of memory): `agency` and `foresight` have `contested`, `act`, `purpose` and `success` do not.
- `technique_care`: electricity passed through a body, a transfusion, embalming, a pretended operation (all `other`).
- An attempt to shape an unborn child by looking at a picture (maternal impression): no technique fits; `unexplained` used.
- An accusation of fact that is false but believed or used by the accuser: neither `reveal` nor `conceal` says it.

## (c) Where the sheet did not decide, ranked
1. A film with several endings (tt0057006): which version to code. I took Ferreri's own; the French version would change `borne_out`, five actions and the fates.
2. Disputed acts (tt0063442, Landon).
3. Acts of a treated person whose aim precedes the treatment but whose means come from it (tt0049363, Benton's revenge). Coded as on the thread.
4. How far a story is followed when its ending belongs to no field (tt0063442, the cave and the Statue of Liberty). Coded, field `none`.
5. A film anthology: the sheet has units only for series. I coded one work with only the tale on a field (tt0062193).
6. Whether a project ends with the death of its researchers when the dossier does not say so (tt0049363). No `halt` coded.

## (d) Units of series too thin to code
None: no work here is in units.

## (e) Minutes per work
The five works were read and coded together, so I have no separate measured times. The whole batch, from reading the sheet's files to the last validation, took about 7 minutes by the clock (start 09:18), roughly 1 to 2 minutes per work.
