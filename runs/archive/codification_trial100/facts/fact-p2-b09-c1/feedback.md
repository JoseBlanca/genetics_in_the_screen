# Feedback, fact-p2-b09-c1

## (a) Rules that were unclear

- **backstory in a film told in flashback** (Womb, tt1216520). The film opens on Rebecca pregnant ("She smiles sinisterly as she begins to reminisce about the events leading to this moment"), then shows the whole story to that point. Read literally ("`yes` if before the first scene as told"), the cloning and Tommy's death are backstory even though they are shown on screen. I applied the rule literally and logged a doubt.
- **Declining a test as the person to be tested** (Fringe, tt1461321: "he refuses to provide a blood sample for DNA testing"). The rule makes the decliner the agent of the declined `discover`, but he is also its `source`. The sheet does not say what `consent` such a patient gets when he is also the agent. I left it `not_applicable` and the validator accepted that.
- **Accidental death in the course of a product's own act** (Fringe: "The creature collapses the driveway, causing a police car to fall into the tunnel and crush it"). Was this a new action by the creature (instinctive), agent `none`, or an outcome of Peter wounding it just before? S4/S5 ("unless a participant acts anew") points both ways.
- **Biologics outside a genetic frame** (Flashpoint, tt2063243). A vaccine's side effect (squalene, ALS) is `care{biologic}` and so genetic by the sheet, but the episode never frames it genetically. It is unclear whether discovering or concealing a biologic's side effect counts as "a genetic fact" (trait not `none`).

## (b) Values needed that the lists did not have

- `origin` for a being "revived" from a dead person's DNA (Miss Borg in Karate-Robo Zaborgar, tt1645048: "made from the DNA of a dead woman... I felt pity and revived you"). It falls between `cloned` and `assembled`.
- `mind` for robots and soldiers under programmed control (Zaborgar, Magnus as a sleeper). None of `person`, `sentient` or `non_sentient` is stated, so I used `not_stated`.
- `affiliation` for a militant separatist or terrorist group (UniSol separatists). I used `criminal`.

## (c) Places where the sheet did not decide, ranked

1. Whether a man's own lab-made "twin" or duplicate is the genetic `source` of the protagonist clone (Universal Soldier: "we're kind of like the same sort of thing"; Gorman's "necessary adjustments"). Relations and the `create` hinge on it.
2. Zaborgar's family: Akiko was "created together with my cyborg mother", while Akitsuki "consist[s] only of father's DNA" and is her twin "from the same cell". These are contradictory and give no mechanism. I chose a `transmit` with agency `not_stated`.
3. `by_heredity` for taking DNA from "leaders" because their DNA is thought better ("Can DNA be from just anyone?", Zaborgar). I chose `yes`.
4. The access facet when an intervention is only said to be "compulsory" once (Flashpoint), or when legal cloning is shown but not who can get it (Womb). I used `not_stated` in both.
5. `narrative_role` of a guest hostage-taker or maker in a police or procedural episode (Xavier, Andre Hughes). I chose `antagonist` for both.

## (d) Units of series too thin to code

None (both series entries are single episodes coded as whole works).

## (e) Minutes per work

- tt1461321 Fringe "Night of Desirable Objects": 15
- tt1216520 Womb: 13
- tt1645048 Karate-Robo Zaborgar: 16
- tt2063243 Flashpoint "Priority of Life": 14
- tt1659343 Universal Soldier: Day of Reckoning: 17
