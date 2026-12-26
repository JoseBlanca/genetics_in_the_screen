# Feedback, conflicts-b04-c1

## (a) The sheet

- **§7 `other.situation`, AC-G1 (tt0090835, tt0105215).** `made` and `lost` do not fit the question whether an unborn, naturally conceived being is a person. I coded `made` as the closest. A value such as `unborn` would help in every abortion story.
- **M6, D4 against D1, abortion (tt0090835, tt0105215).** The claim for the fetus is at once the sanctity of life (received order, D4) and the welfare of another being (D1). The sheet does not say which prevails, nor whether the fetus counts as "others". I took D4 in *Choices*, where sanctity and a soul are named.
- **K5, "a sincere defence in a scene" against "a system, an opponent's formal line" (tt0105215).** In a false documentary every opponent has an interview of their own, so K5 read literally would grant a regime the film presents as persecution. I coded MV-freedom with `framing_disputed: yes`.
- **K5, institutions (tt0113672).** The Medical Board's side rests on one member's line and its later favourable letter. Whether that is a formal line or a granted side is not clear.
- **§6.2, naming the making wrong (tt0094962, tt0098193).** A line counts when "anyone" says it, but §1 discounts figures the work condemns; in *The Dead Next Door* only the condemned cult says it. I followed "anyone". For *Swamp Thing*, the sheet does not say whether an allusion to Frankenstein or "cheat death" is enough; I took it as not enough.
- **§7 MV `outcome` (tt0094962).** `redeemed` comes first in the order even when the regret is a line in the prologue and the violator is then killed for the wrong (Bow).
- **§7 MV `outcome` (tt0094962, tt0098193).** No value says that the violator's fate is untold when the harm stands (Jones). It is also unclear whether the villain's general defeat answers an old theft (Arcane).
- **K7, steps (tt0098193).** Abby's captivity ends by a rescue, "a step with its own outcome", but the same rescue ends the experiment. I kept it inside MV-dignity.
- **§5, MT-D1 pole 2 (tt0113672).** The good of a doctor who breaks rules for a patient is the patient's welfare, which the list for "my" pole does not hold. I coded `freedom+integrity`.

## (b) The fact coding

- **tt0090835**: Marisa's offer to give up the baby rather than lose Evan is not an action. She bears pole 1 of MT-D3 with a dossier quote and no act of hers.
- **tt0094962**: Moulsson's claim that part of Mercer is still human is not an action. The `person` pole of AC-G1 has a bearer, no act and a quote. Bow's regret is not an action either; it is quoted.
- **tt0098193**: Abby's words on Swamp Thing's mind and feelings are not an action. I cited action 19 and quoted the line.
- **tt0105215**: no action or participant for the priest, the author, the Atwood Society, Max Sinclair or Angela Q, nor for the indictment in preparation. Their matters are in `doubts` or quoted.
- **tt0113672**: Jaw's bringing the hearing is only the `instigator` of action 18. The committee member who says Mack has gone too far is not a participant; I used the Board. Sam's and Mack's debate gives Mack no action of his own.

## (c) Minutes per work

The works were read and coded together, not one by one, so I have no separate times. The clock gave about 2.5 minutes from the first dossier to the clean check for all five, about half a minute per work.

The official check reports no errors. My own script (`scratch/build.py`) confirms that ids, orders and relations exist, that each cited act has a bearer or violator as agent, and that quotes are verbatim.
