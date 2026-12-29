# What scientists do to beings: the correction of 28 December 2026, old against new

**The rule.** To modify is to alter whom it changes or was meant to change. Somebody who is only harmed, helped or reached by the change of another is not altered by it. The same rule now
serves the harm table, the deeds and the comparison of creators, from one place (`code/changed_beings.py`). An attempt that was carried out and failed still counts as altering in the
deeds, as you ruled on 25 December 2025.
Commits: the correction `231a25b32`; the results made again `1e0b417c8`.

## For the manuscript: nothing here changes it
Its text (v2, 28 December) uses no number from these two analyses. The only number it has to change comes from the earlier correction of the harm table: **unintended harm in genetic
research, 57% to 56%** (249 of 441 storylines). The manuscript was read, not modified.

## Which analyses were affected
| Analysis | Affected? |
|---|---|
| Harm and problems (`harm_problems/`) | yes; corrected and committed before (`b98939c0c`, `ab1954c69`) |
| What scientists do to a being (`deeds/`) | **yes, corrected now** |
| Creators against those who alter (`creation/`), built on the same cases | **yes, corrected now** |
| The exploration of beings made or changed (`runs/explore`) | yes; corrected before (`2ec799c44`) |
| The other analyses of v1 | no: made again, their files are identical |
| A cross-check of the plot trial (`results/plots/moves.csv`) | has the old reading; nothing else reads it; **not corrected** |

## The six cases that change (720 cases before, 718 now)
| Who | Before | Now | Why |
|---|---|---|---|
| Dr. Roylott, *Sherlock Holmes in the 22nd Century* | alters | no longer a case | he changes himself; the other man affected, Chapman, is only robbed of his work |
| Peter Petrelli, *Heroes*, "The formula" | alters | no longer a case | he himself is changed; his brother Nathan is only flown to safety |
| Bashir and Dax, *Deep Space Nine* (one episode) | alter | use | what is changed is the virus; the patients are only reached by it. What stays is their use of a being |
| Jor-El, *Man of Steel* | creates, with distress | creates, at no cost | the distress was the Council's, robbed of the codex |
| Baxter Stockman, *Rise of the TMNT* | alters, with distress | alters, at no cost | the loss was a company's money |

I told you earlier that 7 cases would change. That was a cruder count: it also took out failed attempts, which your ruling keeps, and it missed people who only lose by a change.

## The numbers that move
| Villains / heroes | Before | Now |
|---|---|---|
| Those who alter, all | 54% / 22% (249 judged) | **55% / 21%** (245) |
| ... at no cost to the being | 38% / 35% | 38% / **33%** |
| ... with distress or captivity | 62% / 17% (34) | **63% / 19%** (32) |
| ... with injury or death | 59% / 17% | **60%** / 17% |
| ... to heal or protect, at no cost | 11% / 63% | 11% / **62%** |
| ... on their own | 58% / 23% | **59% / 21%** |
| ... for a company, army or government | 58% / 18% | **59%** / 18% |
| Those who create, all | 63% / 6% | same |
| ... at no cost to the being | 49% / 11% | **48% / 12%** |
| ... with distress or captivity | 68% / 3% (34) | **70% / 0%** (33) |
| ... to have a child or copy someone, at no cost | 37% / 8% (19) | **35% / 13%** (20) |
| Creators against those who alter, with the same aims | 63% against 72% villains; 6% against 8% heroes | same |
| Creators against those who alter, only those who heal or protect | 46% against 29% villains; 15% against 41% heroes | 46% against 29%; 15% against **40%** |

**Figures.** Both panels were drawn again. One bar changes to the eye: the single hero among creators who cause distress (Jor-El) has gone, and joins the small group who make a child at no cost.

**Conclusions.** None changes. Creators are still villains more often and heroes less often than those who alter; with the same aims the difference still disappears, and among villains turns round;
healing at no cost to the being still makes most heroes.

## Checks
Tests of the rule and of its uses, 14 of them new or rewritten, cover somebody only harmed by the change of another; failed, refused and stopped attempts; a mother carrying the changed child; and an unread
case, which stops the build. All 1,315 tests pass. Four independent reviewers recomputed the numbers.

# Second correction: genetic care, and losses of third parties (approved on 28 December 2026)
Commits: `114dbd227` (rules, table, tests), `055bc0146` (results made again). 718 cases before, **716** now. The manuscript uses none of these numbers.

## Genetic care: the definitions
All 87 acts of genetic care by a practitioner were read, not only those behind the 42 cases, by two readers working apart (`runs/care/`). They agreed on 73; the other 14 were settled from the dossiers and are marked in
`source_data/genetic_care.csv`.

| What the care does | Acts | Counts as | Example |
|---|---|---|---|
| Changes the genetic material: genes put in, repaired, switched on or off, or such a change undone | 16 | alters | the gene repair that saves Sandoval, *Earth: Final Conflict* |
| Another biological treatment: cells, blood, vaccine, hormone | 53 | **treats** (new) | the salmon vaccine, *The Fortress* |
| Ordinary medicine done for what genetics tells | 2 | **treats** | the stomachs removed for an inherited risk, *Grey's Anatomy* |
| Only tests or observes | 0 | observes | none |
| Not medicine: hides, rescues, frees | 13 | no genetic act | the baby hidden from his pursuers |
| The sources do not say | 3 | **treats** | the vial of "the cure", *Picard* |

"Treats" is a kind of its own, so none of these uses of genetic knowledge is lost. It stands between using and observing, is in every table, and is named at the foot of both panels, which do not draw it.
The least certain line is switching genes on or off without changing them (about six acts, such as the pills in *Vampires*): counted as altering.

## Effects
- 33 people change: 27 now treat, 4 use and 2 observe. **Those who alter: 253 to 220.** Five have another aim, because the healing was in hiding a child.
- **Third parties.** Two people are no longer cases: Kevin Poe (*Seven Days*) and Frederic Downing (*Resident Evil: Degeneration*) only steal a germ from a laboratory. Two keep their case and lose the cost: Robbie McCain (*ReGenesis*) and the company's
  scientist in *Drop Dead Diva*. The loss is kept: 13 cases are marked as having one.

| Villains / heroes | Before | Now |
|---|---|---|
| Those who alter, all | 55% / 21% (245 judged) | **57% / 19%** (214) |
| ... at no cost to the being | 38% / 33% | **43% / 29%** (62) |
| ... with distress or captivity | 63% / 19% | **64% / 16%** (30) |
| ... with injury or death | 60% / 17% | **61% / 15%** (122) |
| ... to heal or protect, at no cost | 11% / 62% (40) | **14% / 60%** (27) |
| Those who treat | with those who alter | **23% / 53%** (26, in 20 works) |
| Those who create, all | 63% / 6% | same |
| ... to have a child or copy someone, at no cost | 35% / 13% (20) | **39% / 12%** (21) |
| Creators against those who alter, with the same aims | 63% against 72%; heroes 6% against 8% | 63% against **71%**; 6% against 8% |
| ... only those who heal or protect | 46% against 29%; heroes 15% against 40% | 46% against **27%**; 15% against 40% |

**Conclusions.** None turns round. Those who treat without touching the genes look like those who observe (53% heroes both), and leaving them out brings those who alter a little nearer to creators: 57% against 63% villains. The groups who
treat are small.

## Left as they are: people whose own body is used
- **Martin Fenwick**, *Sherlock Holmes in the 22nd Century*, clones the thumb of an inventor from a stolen blood sample to open his safe. The inventors lose only goods, but the blood is one of theirs, so the distress stays. If he counted as a rival's loss, one creator would move from distress to no cost.
- **Dr. Calabresi**, *The Cat o' Nine Tails*, blackmails a man he has tested; not judged, so in no share.
