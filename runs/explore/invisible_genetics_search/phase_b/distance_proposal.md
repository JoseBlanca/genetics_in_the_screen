# How far is the scene from the genetic step? A proposal

2026-12-31. **Adopted by the curator the same day,** with the names in `distance_test.md`, as **categories and not a scale**, scene by scene, several
allowed. So rule 2 below ("the closest level") is dropped: every category shown is listed. The rest is the proposal as it was made.
The trial on 32 passages is in `distance_test.md`.

## The distinction
| | Level | What the scene shows | Examples |
|---|---|---|---|
| 1 | **Product used** | somebody uses a thing whose making involved genetics | injecting insulin, drinking lager, sowing bought hybrid seed |
| 2 | **Procedure that depends on genetics** | an inherited characteristic, or DNA, is read or matched **as a means to something else** | matching a donor, identifying a suspect, proving paternity, tracing an outbreak |
| 3 | **Inherited characteristics are the object** | they are themselves chosen, crossed, altered or investigated | choosing parents in a herd, making the bacterium that gives insulin, testing for a hereditary disease |

**The test between 2 and 3:** what does the person in the scene want to know or change? If it is the inherited characteristic, 3. If it is
something else (who, whose, compatible or not), 2.

## Rules
1. **Code the scene, not the application.** Insulin is at 1 when injected and at 3 when the bacterium is made. Fixed labels by application would hide this.
2. Give the closest level shown, and list the others.
3. **It is not visibility.** A breeder choosing a ram is at 3 even if nobody mentions heredity. A police scene is at 2 although "DNA" is said
   ten times. Distance is what is done; mechanism, terminology and attribution are what is conveyed. Clarification 02 stays as it is.
4. Level 1 needs outside knowledge to be linked to genetics at all. Insulin in 1950 is not a product of genetics. It needs R010's dates.
5. Level 3 has two parts to be kept apart: **3a**, choosing, crossing or altering; **3b**, looking for an inherited condition or advising on it.

## Can the present data tell them apart?
**Applications: yes. Titles: roughly. Scenes: no.**

| Source | What it gives | What is missing |
|---|---|---|
| R010's layers (53 rows) | product, activity, process and genetic contribution of each application, in separate columns: enough to say which levels an application *can* have | which one a scene shows |
| R011's queries | each looks for certain words, so most fall at one level | the words do not settle modified crops, breeding as a trade, insemination, sourdough, sterilisation and prenatal scans |
| Blind sheet, "thing only" or "step" | whether the lines show what is done | not the same: "step" covers levels 2 and 3 |
| The project's coded acts | make, change, find out, use or give, with the technique | whether a test looks for the characteristic or uses it. These works were also chosen for showing genetics |

Titles found by the frozen queries, by category. **Retrieved, not confirmed; precision differs between them.** A title can be in several:

| Category | Titles with it | Titles with only it |
|---|---|---|
| 1 | 2,065 | 1,804 |
| 2 | 14,396 (mostly police) | 14,014 |
| 3a | 730 | 494 |
| 3b | 372 | 281 |
| Words do not settle it | 1,576 | 1,345 |

## What it is good for
It guards against a false finding. If genetics is named less for insulin than for breeding, the reason may be that an injection is far from the
genetic step, not that fiction hides it. **Compare visibility within a level, or show the level beside it.**

It also exposes an imbalance: R012's draft pairs insulin (1) with another medicine (1), which is fair, but averages it with donor
matching (2) and breeding (3).

## Decisions for the curator
1. **Is a test for a hereditary disease level 3?** Recommended: yes, as 3b, reported apart. The inherited characteristic is what is sought.
2. **Is planting hybrid or modified seed level 1?** Recommended: yes. Making the seed is 3a.
3. **Where to add it?** Recommended: one more question in R012's facts sheet before it is frozen, not a recoding of anything done.

The queries behind each category are in `feasibility.py` (`DISTANCE`).
