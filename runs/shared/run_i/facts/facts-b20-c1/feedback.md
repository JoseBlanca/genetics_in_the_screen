# Feedback, facts-b20-c1

## (a) Rules that were unclear

- **Harm done with the means of care (tt7967412).** "begins injecting Padín with heroin, telling him it is his medication". §2.1 makes "a murder by a false prescription" `medical`, but §5.4 gives no value for a means of care turned to harm: I wrote `technique_care: drug`, `practice_status: established` (the technique, not its misuse).
- **A false certificate refused (tt7967412).** "to force him to certify that Padín is "nuts"". §5.2 says a declined act keeps the act declined; here that is a `conceal` (a falsification) with `success: stopped`, which reads oddly.
- **Taking body parts for a transplant by someone who is no clinician (tt7995346).** "Bram attacks Norris at the laboratory and cuts off his hands". It is both the material of a transplant and a violent attack. §5.4 does not say whether getting the parts "does the field's practice". Coded `field: none`.
- **One study in two fields (tt8461042).** The study gives a drug and observes behaviour. The sheet does not say whether to split it or join it; joined, the validator warns on every act about the study as a whole.
- **A weaponised virus of unstated making (tt8800384).** "Nothing is said about how the virus was made." §5.4 asks for a `create` when a germ is made or developed. A germ that is only bought and planted is not clearly covered. I coded no `create`, and `origin: not_stated`.
- **A blood remedy that works through descent (tt8800384).** §5.4 makes a remedy genetic by its method or words, and `by_heredity: yes` makes any act genetic. A serum sought in one people's blood because they are immune by descent falls between the two.
- **`practice_status` of an attack by a lay person (tt8800384, action 2).** "Vesna is the one who planted it". §5.5 gives `not_applicable` for an attack or an inquiry by someone who is no scientist or clinician, but the validator refuses it on a `free` and a `use` with a field. I wrote `not_stated`.

## (b) Values missing from the lists

- `social_axis`: `sexual_orientation` (tt8461042, aversion therapy offered to a homosexual nurse); proposed in the file.
- `act`: nothing fits a will or gift that favours one person and cuts out another (tt7967412, action 15); coded `care`.
- `kind`: nothing for a voice that may be hallucinated (tt7995346, the television voices); coded `contested`.

## (c) Where the sheet did not decide, ranked

1. tt8800384, actions 15 and 16: is Serbum genetic, and is giving it `modify` or `care`?
2. tt7995346, action 7: field of the killings that supply the hands, and one action for several victims.
3. tt8461042, actions 2 and 3: consent of paid volunteers in need, and of the raised dose, where the files say it is disputed.
4. tt8800384: whether the released virus needs a `create`.
5. tt7967412, action 16: Julia's death, whose cause and agent the files do not give; coded because it ends her story and Mario's.
6. tt8800384, `story_end` of Maks, Vesna and the Drakulas: the population is wiped out, but their own deaths are not stated.

## (d) Units too thin to code

None: no work is a series.

## (e) Minutes per work

Clock time between my first and last command on each work, rounded; the reading of the sheets is not included.

- tt7967412: 1.5
- tt7995346: 1
- tt8461042: 1
- tt8800384: 2
