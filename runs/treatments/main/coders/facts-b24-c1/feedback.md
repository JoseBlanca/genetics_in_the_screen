# Feedback, facts-b24-c1

- **Test subjects who are also patients (Æon Flux, The Nutty Professor).** The sheet says that test subjects are never recipients, but Una and group 7B have the illness being treated and are cured. I made them recipients. The hamster Shelley, said to be alive thanks to the formula, I kept as a test subject. A rule for trials on people who have the illness would help.
- **Laboratory animals that lose nothing (The Nutty Professor).** It is unclear whether the mere use of an animal in a test is a loss of "the use of their body". I coded `nobody`.
- **Supernatural cures that are also the defeat of the villain (Isola).** Manabe draws the spirit out of Chihiro and dies with it. I added it as a treatment and made it the main one; the sheet does not say whether the invading spirit is somebody who pays or the illness itself.
- **Relief followed by suicide (Isola).** The old man is calmed and later kills himself, for a reason not told. `benefit` = `yes` with `lost_later`, or `no`, are both defensible.
- **General practices (World of Tomorrow Three).** Cloning for a longer life is told as a custom of the future, with no particular patient. I coded it with `other_group`; the sheet does not say whether a practice counts.
- **A treatment agreed but not seen given (Whipped Doggie).** The medication contract is `not_told`. The past stay at Woodburn and the refusal to go back could be one treatment or two; I used one.
- **Remedies for a population's sterility (Æon Flux).** Replacing births by cloning is a solution but not clearly a treatment. I left it out.
- **Powers as a side effect (The Spider-Woman and the Fly).** Whether a serum that gives powers is `genetic` when no file says that it changes genes is unclear; I put `genetic` and `medical`.
