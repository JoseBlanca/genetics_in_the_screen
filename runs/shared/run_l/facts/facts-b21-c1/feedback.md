# Feedback, facts-b21-c1

One work: tt0493327, Covert One: The Hades Factor. 34 actions; validator: 0 errors, 0 warnings.
(Action numbers as in the file.)

## (a) Rules that were unclear
- **Exposing people to a made germ as an experiment** (action 2; "Those men were intentionally exposed to create a vaccine."). §5.2 makes an experiment on people a `use`; §5.4 names only `care`/`damage` with a biological agent as genetic, not a `use`. Coded as one `use`, `genetic` and `medical_research`, technique `biologic`.
- **Buying or carrying off a held germ** (action 6; "Rachel Russell buy vials of a virus"). §5.4 says its "release, spread and use" are genetic; whether a purchase is a use is not said.
- **Infecting a willing carrier** (action 14; "Hassan's group infects a volunteer, Ubayy"). `use` (made to serve another's ends) or `damage` (intended worse). Coded `use`.
- **`practice_status` of an attack.** §5.5 gives `not_applicable` for "an attack by someone who is no scientist or clinician", but the validator rejects it on a `use` or `free` with a field (actions 5, 6, 14, 25) while accepting it on the `damage` (action 16). The first four carry `unheard_of` or `not_stated` for this reason.
- **`stance` on a `reveal` whose topic is `knowledge`.** §5.5 makes it `not_applicable`, yet the validator asks for it to be written.
- **Release and spread** (actions 5 and 10). §5.2 puts the outcomes of a release on the `free` and later spread on the pathogen; where the dossier gives only totals of dead, the split is arbitrary and the same deaths can appear twice.

## (b) Values needed and not in the lists
- No act or purpose for buying, trading or handing over a germ or sample; `use` with purpose `acquire` was the closest.
- No `profession` for an army medic who later runs a clinic; `paramedic` was the closest.
- No proposal was made.

## (c) Where the sheet did not decide, ranked
1. Whom to hold responsible when the dossier's sources disagree or leave it open: the exposure of the soldiers (CIA, military, or for the company), and whether Haldane ordered the attack or only paid Addison.
2. An ending that is assumed: Addison falls into the river, no body is found (`death` coded, with a doubt); Haldane is shot and nobody says that he dies (`[]`).
3. How far a conspiracy plot stays on the thread. Ends of stories are protected, so the last third of the plot enters almost whole and the count passes the target of 15.
4. Technique when manipulation is only "probably" found: `engineering` was chosen over `not_stated`.
5. The cover-up, ordered early and completed at the end: one `conceal`, placed at the end.

## (d) Units too thin to code
None: the series is one storyline. The dossiers rest on dialogue without speaker labels, so acts shown without words (Sophie's infection, Griffin's death, Addison's fall) are thin.

## (e) Minutes per work
- tt0493327: about 4 minutes (by the clock, from the first reading to the clean validation).
