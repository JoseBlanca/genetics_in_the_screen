# Feedback of facts-b24-c1

Work: tt1190634, The Boys. 147 actions in ten units.

## (a) Rules that were unclear

- **Technique of a power-giving serum** (sheet 5.4). `modify` names "serum" among its cases, but the technique list has no value for it. Compound V is "a chemical serum" (2.3), and one page says that it mutates organic compounds. Coded `mutagenesis` throughout.
- **Taking a change away** (5.4). Radiation "burns V out of the body" (3.7). `mutagenesis` is "only when framed genetically"; the sheet does not say how to code undoing an earlier change.
- **An experiment that changes its subjects** (5.2: a `use` and a `modify`). Applied to the old trials, Sage Grove, the farm animals and Kimiko's radiation. Where the aim is a product and not knowledge (Homelander's terrorists, Kimiko's captors, 1.4 and 1.8), only the `modify` was coded. The rule does not separate the two cases.
- **Mentioned fields outside every settled storyline** (2.1, format "Shape"). `fields` takes one record per unit, so `veterinary` (dog, 5.5) and `mind_not_stated` (the church, 2.1 and 2.2; Kimiko's session, 4.2) had no place and are left out.
- **`practice_status` on `raise` and `confine` by a layman** (actions 42 and 111). The sheet says `not_applicable` when no practice is carried out; the validator refuses it on an act of a field. Coded `not_stated`.
- **A killing that ends a laboratory** (5.1, A7; 4.4). Coded both as `damage` to the staff and as `halt`, though it is one act.
- **The settled fields and the settled units differ.** The fields list has "Sage Grove" and "Stormfront's master race" as storylines; the units do not. Both were coded in "Compound V".

## (b) Values needed that the lists did not have

- technique `serum`, and technique `removal` (undoing a change). Both are in `proposals`.

## (c) Most important places where the sheet did not decide, ranked

1. The technique of every dosing with V, and of the loss of powers.
2. The unit of an end that closes several storylines. Homelander's death is in "Taking powers away", but it also ends "Homelander's making", "Ryan" and "V1", whose `story_end` cannot show it unless the action is cited from another unit.
3. Whether each strengthening of the virus is a new product. Three virus participants were used.
4. Consent of locked-in patients when the source says that it is not stated (Sage Grove): `not_stated`, not `overridden`.
5. The planned taking of Maeve's eggs (3.7): not coded, as a plan not carried out, although it is the only present-day act of assisted reproduction in the series.
6. Ashley's injection of V (4.8): a genetic act in no settled storyline; not coded.

## (d) Units too thin to code

None. "Ep 3.4 Glorious Five Year Plan" has only three actions, but its story is complete. Seasons 4 and 5 rest on wiki pages and recaps, so motives and consent there are often `not_stated`.

## (e) Minutes

tt1190634: the start was not logged. From the central conflicts (00:25) to a clean validation (00:31) about 6 minutes; the reading before that is not included.

## Helper files

`scratch/` holds the coding in shorthand and `join.py`, which expands it. Every quote was checked word for word against the dossiers. The final file is `tt1190634.facts.json`; running `join.py` again overwrites it.
