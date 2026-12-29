# Feedback, warnings-b06-c2

## Where the sheet was unclear or forced a choice

- **tt0107662 The Rice People, E2.** Care is out of reach (distance, cost, the crop), but nobody refuses it, so
  `agents` is empty. The sheet allows `[]` only for a danger voiced about no one; a harm shown with no agent is not covered.
- **tt0107662, E3.** The cage is built by villagers, not by anyone who treats. The sheet does not say whether confinement by
  lay people is "treatment or confinement forced on people"; I followed the field in the fact coding.
- **tt0107662, `nature_practice`.** The toll of farm work on those who do it fits none of the three set sentences.
- **tt0112908 Drzewa, `sufferers`.** No value covers plants. I used `animals` for the plants that may feel pain. F2 names only animals.
- **tt0112908, W1.** The study leads to the felling only through envy; how indirect a chain may be is not stated.
- **tt0112908, F1.** Trees kill people, but no file traces it to the study, so F1 is not entered.
- **tt0114372 A Season of Hope, `stance`.** The remedy ruins the family and may still be right. I chose `open`.
- **tt0114372 and tt0117909, first set sentence.** It joins poisoning the land and harming those who live from it. In the first
  work the people are harmed without poison; in the second the danger is to hired labourers and only voiced.
- **tt0116329 Fly Away Home.** Harm to animals by those who manage them has no code: F2 is only for research, and no set sentence fits.
- **tt0116329, W1.** "Serious harm" is not defined for accidents that heal; I entered the danger because a character voices it.

## Dangers put under `other`

- tt0107662: People who live from working the land will be worn out, driven mad or killed by the work it demands.
- tt0112908: What scientists learn about nature will be twisted or resented, and will set people to destroy nature and each other.
- tt0112908: Those who study living things will make them suffer, even those nobody believes can feel.
- tt0114372: The way the land is worked, or the remedy against pests, will poison or exhaust the land and harm those who live from it (set sentence).
- tt0116329: Those in charge of managing animals will maim them or lock them up to keep to the rules.
- tt0116329: Untried work with animals will put the people who attempt it, and the animals, in danger.
- tt0117909: The way the land is worked, or the remedy against pests, will poison or exhaust the land and harm those who live from it (set sentence).

## Minutes per work

About 7 minutes for the five works, read and written together: about 1.5 each on average, not timed separately.

## Procedure

The works were read together and the check was run once, after all five files were written, not after each work.
`scratch/show.py` prints a compact view of the fact codings; for the last four works I read `facts.json` through it (not every field), and tt0107662 in full.
