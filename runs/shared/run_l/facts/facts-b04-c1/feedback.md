# Feedback, facts-b04-c1

## (a) Rules that were unclear
- **An act of a field left out of the settled fields** (tt0616583, the CDC "Sends \"an emergency kit. A truckload of smallpox vaccine\""). §2.1 says it takes the settled field of its thread, trait `none`; §5.4 says `genetic` exactly when its rows make it genetic, and that ordinary vaccines are `not_applicable`. The validator refuses `genetic` with technique `not_applicable`, so I coded field `none`, with a doubt.
- **Undoing a genetic change** (tt0519432, "Bruce hits Terry with a dart containing the cure"). By key A2 the antidote is a `modify`; by A3 and the gene-therapy case in §5.2 it is a `care`. I coded `modify`, purpose `heal`.
- **`identification: no` while DNA tests are part of the story** (tt0629573, "a five-point match to the sample from the crime scene"). §2.1 reads as if only `yes` puts the DNA identification on the thread; S1 (a) admits every act of a driving field. I coded the tests.
- **`practice_status` of acts by lay people** (tt0504733, "the team blows up the lab"; tt0652156, the clones' servitude; tt0616583, the vaccine taken for sale). §5.5 gives `not_applicable` to an exclusion or an attack by someone who is no scientist or clinician, but the validator asks for a value on a `halt` and a `use`. I wrote values. It also warns when the agent is `not_stated`, though the sheet says that an unnamed person is a human agent (tt0504733, action 4: warning left, value kept).
- **An idea taken up while doing something else** (tt0504733, "You've been playing God"): the turn and the words became two actions.
- **A sketch show as one work** (tt0652156): two unconnected stories on two fields, no settled storylines, one `central_conflict`. The sheet has units only for series.

## (b) Values needed that the lists did not have
- `trait`: what a sample is (a weapon germ or vanilla extract, tt0616583). Closest: `origin`.
- `act`: selling a germ or a weapon ("sold biological weapons to both sides during the Iran-Iraq War", tt0504733). Not coded.
- `profession`: pharmacist (tt0652156). `other` used.

No term was entered under `proposals`.

## (c) Where the sheet did not decide, most important first
1. Antidote as `modify` or `care` (tt0519432, actions 13 and 16).
2. A weapon threat that proves fake (tt0616583, action 3): `conceal` with a genetic topic, not a `free` or a `damage`.
3. `borne_out` of "a father's evil is inherited" (tt0629573): `no`, although the son shares the father's fixation.
4. Whether the son's silence is `by_heredity` when he only believes in the inheritance (tt0629573, action 9): `yes`.
5. Consent of a subject held by lies about something else, a sister's health (tt0504733, actions 2 and 3): `deceived`.
6. Units and order in a sketch episode (tt0652156).

## (d) Units too thin to code
None: no work here is coded in units.

## (e) Minutes per work
The five works were read together and four were coded in one pass, so there are no separate measured times. By the clock, from the start of the coding to the first full validation: about 9 minutes for all five (22:14 to 22:23), of which about 4 for reading and tt0504733, and about 5 for the other four together.
