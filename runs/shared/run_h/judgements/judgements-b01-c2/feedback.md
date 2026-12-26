# Feedback: judgements-b01-c2

## (a) The sheet

- **§9, driving fields and mentions.** The sheet gives directions "for every field that drives the story, never for one only in the background", but the facts list `mention` fields too. I took `central` and `relevant` as driving and `mention` as background, in all five works. One line saying so would help.
- **§4 and §5, a good practice on a losing pole** (tt0031909, action 3). The research is contested only because Gillespie overworks. The carry-over then counts against the field, though the work esteems research. I kept the act and overrode the knowledge sought (K3). A rule for "contested for a reason outside the field" is missing.
- **§4, clashes between MV and WK** (tt0031909). A quack is `condemned` by the violation and `contested` by the losing way of knowing, so every healer story clashes by construction (four elements here). Could the MV prevail?
- **§9 D2c against stopping a quack** (tt0031909, action 14). Telling a true diagnosis is `0`, but here it is told in order to stop the healer. I gave `1`.
- **§9 D4** (tt0062193, action 6). The practice is shown neither good nor only in villains' hands; Spalding is neither. I gave `1`.
- **§6, an agent-less death that ends a story** (tt0057006, actions 13 and 15) must be judged, but only `unmarked` is possible.
- **§9, showing a person for an inborn condition** (tt0057006, actions 1 and 17). The facts give field `genetic`; no direction row covers it. I gave `0`, so the main violation of the film does not count toward `genetic`.
- **§10 portrayal, research with no result** (tt0031909). "At work with no good or harm to anyone" gives `neutral`, but a work can champion a research without showing results. I gave `positive`.
- **§10 `weighs_people_first`** (tt0057006, the Paris doctor). It is unclear whether speaking past the patient "overrides" her. I gave `no`.
- **§10, subjects held as animals** (tt0063442, action 5). It is unclear how much the captivity of the subjects counts against a sympathetic researcher. I gave `endorsed`; `contested` is defensible.
- **§7, a pending trial as a fate** (tt0063442, Zira and Cornelius). The facts code it as `loss`; it is only announced.

## (b) Scientist descriptions

- Too thin: Dr. Carboise (tt0031909), Bradshaw's assistant (tt0049363), Galen (tt0063442) and the birth doctor (tt0057006, whose lines are unlabelled). The descriptions say so.
- Three to six sentences fit everyone. For a person with two records, the text on the manner and the ending tends to repeat (Gillespie, Kildare).

## (c) Facts and conflicts

- tt0049363: the officers killed have no `story_end`, though action 8 kills them; the policeman killed in action 9 is not among its patients.
- tt0063442: Dodge has no `story_end`, though action 3 kills him.
- tt0062193: Sevard's end is not told, so he has no fate, although his violation is `defeated`.
- tt0057006: the doctor's study (12) and the museum (16) are in no entry, so I left them unjudged. The result depends on the version chosen: in the French one `medical` would be `mixed`.
- tt0057006: action 3 has Maria as agent of a study that others proposed; the offer by the professor and Antonio is not an act of theirs anywhere.

## (d) Minutes

The five works were read and written together, in about 5 minutes by the clock, so there is no measured time per work. Divided evenly it is about 1 minute each; the largest were tt0031909 and tt0063442.

## How the files were made

The values, reasons and texts are mine, in `scratch/build.py`. That script fills in what the entries carry by the table of §4 and marks each value as carried, overridden or clashing. `scratch/quotes.py` checks the references and that every quoted phrase is in the sources.
