# Feedback, settlefacts-b27

What the sheet does not settle:

- **A standing medication that the patient pauses** (Memoriam). `refused` is defined as "before it can act", but the only act listed is the pause. I coded the whole course (`given` = `yes`, with benefit); coding only the refused doses turns `benefit` and `stance` round.
- **An earlier patient of the same trial** (Science for Sale). Is she somebody the remedy was "tried on" for the later patients (`pay_test`), or only a recipient of her own treatment? I took the second, so as not to count her death twice.
- **Deaths by contagion from a treated patient** (Science for Sale) fit none of the three ways of paying, although the treatment caused them. They leave no trace in the slots.
- **When the carer is also the guardian** (Lupin): `guardian_agreed` or `not_stated`? I took `guardian_agreed`.
- **Advice to one person about another** (Bhari Taraganam): the one who consults or the one talked about? I took whoever is meant to be helped: the men who want to keep the women afraid, but the absent friend in the other consultation. `other_end` = `control` then falls on people who are not recipients.
- **An appointment made under a pretext** (Bhari Taraganam): I kept it as `stopped`.
- **A single scene of pressing the patient** (Psych:9): how much is needed for `abuse` in `other_end`? I left it empty.
- **A course that is sabotaged halfway** (Blackenstein): "unless the remedy or its result changes" splits it in two, but `lost_later` and `harm` = `yes` could hold it in one. After the split, `lasts` for the first part is awkward: the arms remain, the recovery does not.
