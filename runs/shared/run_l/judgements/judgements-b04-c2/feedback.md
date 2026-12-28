# Feedback, judgements-b04-c2

## (a) The sheet
- **§9, practitioner by argument** ("clearly argues for one"). By the letter it takes in altered henchmen who defend the practice (tt0519432: Ramrod and King Cobra, but not Tigress, who does not speak for it). They have no act of the field in the facts, so the script ignores them. A line on followers and products who argue would help.
- **§9, practitioner by a single test.** Heroes who get one DNA test done to diagnose a victim, and then destroy the programme, become practitioners of genetics with direction `-1` (tt0504733, the H.E.A.T. team). Odd, but it follows the rule.
- **§9, heroes who use the product to stop it.** Batman injects antidote and serum (tt0519432, 16 and 18): "applying a product counts" against "stops a product or a programme" is not a practitioner. I took the second.
- **§9 D5, a cure and a disarming with the same antidote.** Curing Terry is `1`, taking the change from the thugs `-1` (tt0519432, 13 and 16). The rule on genetic cures does not say what to do when the technique of the antidote is not told (a drug would be `0`).
- **§9 D3, an idea that is a warning** ("a bioengineer could make an unstoppable virus", tt0616583). It proposes nothing. I read it as a warning, endorsed `-1`; as a claim of feasibility it would be `1` condemned. The count is the same.
- **§9, lay people in medicine.** Someone with no profession who makes and gives the cure as their part in the story (Bruce Wayne, tt0519432) is neither a relative who nurses nor a healer. I included him.
- **§10, `neutral` or `mixed` for a field with small signs both ways** that the work does not weigh (psychological in tt0629573). I took `neutral` for the portrayal and `mixed` for the outcome.
- **§6 and mockery** (tt0652156). §0 says that mockery is contesting, but not whether a mocked practitioner in a sketch where nobody is hurt counts against the field. I took `neutral` for medical.
- **§4, carry-over in satire.** The relatives of the victims are carried `condemned` (tt0652156), though the sketch hardly blames them. I did not override.

## (b) Scientist descriptions
- Three to six sentences fit Kaufman, Cuvier, Bruce Wayne, Burnhardt and Fowler.
- Too thin: the Soviet Union (tt0616583, one line of dialogue), the Committee for Holocaust Reparations (tt0652156, one line), King Cobra (tt0519432). For the H.E.A.T. team the files do not say who ran the test.
- The enrichment describes John Doe as doing scientific work (tt0616583); by §9 he is not a practitioner (he only identifies), so he has no row.

## (c) Facts and conflicts
- tt0629573: Phoebe Morton is killed by action 5 but has no `story_end`; her fate is given on that act.
- tt0519432: the attack on Young and Gordon (10) and those of the changed Terry (11, 12) have no harm outcome, so 11 and 12 are outside the minimum set. Chelsea promotes the institute in the dossier but has no such act.
- tt0504733: the lab worker who reports on the blood samples is not a participant.
- tt0616583: the threat with the vials (3) has no harm outcome.
- The facts and conflicts were otherwise enough. No overrides and no clashes in the five works.

## (d) Minutes per work
The five works were read together and written together, so the times were not taken one by one. From the first reading of the sheet to the clean check: about 4 minutes in all by the clock (02:48 to 02:52), under 1 minute per work on average.
The files were built by `scratch/build.py`, which computes the carried values from the conflicts files.
