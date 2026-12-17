# Feedback: fact-p2-b16-c1

## (a) Rules that were unclear

1. **S1 (b), products acting from their made powers** (Dark Angel, every episode). The rule puts "made nature, powers or purpose" on the thread. In this series the heroine uses her engineered abilities in almost every scene: she wins at roulette in C.R.E.A.M., fights, and leaps. The Stitch and Ruth examples do not separate "an act that comes from the powers" from "ordinary life lived with the powers". I coded only the acts where the made nature is the point: Brain's predictions, Marrow's blood, Mia's telecoercion and Ben's killings.
2. **S1 (b), "how its status leads others to treat it"**. The rule does not say whether this needs `by_heredity: yes`. Transgenics are hunted, sold, tested and shot because of what they are: "Each one of you is worth millions", "her genetic code is worth millions", Sung shooting the hunchbacked transgenic. I coded `by_heredity: yes`, technique `none`, trait `whole_genome`, and that makes these acts genetic. A short rule on hunting or trading made beings would help.
3. **story_end across units** (Zack). His suicide ends the "Tinga" arc ("Zack, also captured, commits suicide to provide Max with his heart"), and "Some Assembly Required" brings him back alive in the "Manticore" arc. The sheet allows one record per unit but does not say what to do when a later unit undoes an earlier ending.
4. **Units and the enrichment table**. The prompt says to use the table's arcs and episodes as units. The table also lists "premise setting" episodes with no genetic act, and §2 does not say whether such episodes stay as units with no actions or are left out. I left them out (feedback d).
5. **`transmit` with a nonvolitional agent: `expression`**. The Bad Seed example uses `as_predicted`. When nobody predicted anything (Gem's baby), it is not clear whether to use `not_shown` or `not_applicable`.

## (b) Values I needed that the lists did not have

- `trait`: a target genotype. Max's virus is "genetically targeted to my DNA", and Cyril's plague works through the epicanthic-fold gene. I used `identity` and `ancestry` and filed a proposal.
- `trait` has no `lineage`, though `genetic_status` does. For the cult's breeding I used `ancestry`.
- `purpose`: "destroy evidence / cover up" (Renfro burning Manticore, the nurse sent to kill Max before she talks). I used `evade`.

## (c) Where the sheet did not decide, ranked

1. Whether the hunts, sales and killings of made beings count as `by_heredity` (above). This changes how many genetic actions the series has.
2. How large a unit should be in a 42-episode series. The arcs come to 28–30 actions against a target of 15. Merging further would drop maker-against-product acts and the ends of stories.
3. Twin or clone for Alec and Ben, both made from one genome at Manticore (`identical_twin` against `clone`, "made as a copy").
4. Whether an unclear "designer disease" (AN918, "a better virus", "a biological agent") is a genetic create. I followed the biological-words rule.
5. Whether built-in flaws (seizures, heat, the barcode "etched into our genetic code") count as harmful product outcomes. The validator warns on them; I kept them as harm because the dossier shows Max suffering them ("I'm a lemon", "freak show").

## (d) Units too thin to code

- **C.R.E.A.M.** (S1E3): genetics appears only as Max's enhanced skill at gambling and fighting. There is no genetic act.
- **Out** (S1E8): one line about Max as a "genetically-engineered universal donor".
- **Art Attack** (S1E10): only Max's jokes about her DNA, plus the first sign of Logan's recovery. I coded that sign as a later outcome of the transfusion.
- **Haven** (S1E14): Max's engineered seizures only take her out of the fight. The story (a town's post-Pulse killings) is not genetic.
- **I and I Am a Camera** (S1E17): Lydecker's line "designed to kill", recalled. Nothing else is genetic.
- **Boo** (S2E5, in the "Freaks in public" arc): almost all of it is a dream. It is not coded.

## (e) Minutes per work

- tt0204993 Dark Angel: about 95 minutes (reading 43 dossiers, about 45; coding and validation, about 50).
