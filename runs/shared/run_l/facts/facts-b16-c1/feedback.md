# Feedback of facts-b16-c1

## (a) Rules that were unclear
- **Consent under a non-volitional agent** (tt7904182, "a virus turning people into zombies"; tt9256664, the bus passenger). §5.6 asks for consent in every act of a field, but a pathogen asks nobody. I wrote `overridden` for the zombies and `unaware` for the passenger who took the wrong bag.
- **Deploying a made animal** (tt7904182, "airdropped on the infected country"). §5.2 says that a made creature's release is not genetic; §5.4 says that any act `by_heredity: yes` is. A creature used for what it was designed to do falls under both. I coded genetic, technique `none`.
- **A zombie virus of unexplained origin** (tt7904182). A2 makes it `modify` {contagion}, which is genetic; the biological agent row makes an unexplained natural outbreak not genetic.
- **An attack stopped under way** (tt9256664, "one of them threatens to infect a bus"). "Plans never carried out: not coded" against `success: stopped`. I coded `free`, `stopped`.
- **`practice_status` for users of a germ weapon and for police** (tt9256664, actions 6, 8, 11). The sheet says `not_applicable` for people who carry out no practice; the validator refuses it on some acts and accepts it on others (tt9034308, 12 and 13). I wrote `not_stated` where it refused.
- **`carrier` or `affected`** for a woman who carries an engineered child and is called its mother, when the egg's source is not said (tt9612136, Shiksha).

## (b) Values needed that the lists did not have
- An act for a spontaneous recovery (tt9034308, Leo wakes): written as a later outcome of his nursing.
- No other term was needed; `proposals` are empty.

## (c) Where the sheet did not decide, ranked
1. tt9612136: whether Nisha enters the asylum willingly. The reviews say that she is framed; the enrichment says that she offers to go in. It decides the consent and order of actions 11 to 14.
2. tt7904182: the deployment of the made dinosaurs, genetic or not.
3. tt7904182: who makes the dinosaurs and who speaks the unlabelled warnings.
4. tt9034308: the clone and the donor repelling each other, an outcome of the cloning or an act of its own.
5. tt8198494: whether a drink given in test marketing is an experiment on people (`experimental: yes` chosen).
6. tt9612136: selling inmates' blood and organs, left out because `medical` is only a mention.
7. tt9256664: the officer's collapse, whose cause is not stated.

## (d) Units too thin to code
None: no work was in units. tt7904182 and tt9034308 are `thin` because their files do not tell the ending.

## (e) Minutes per work
From clock readings between validator runs, rounded; the reading of the sheets is not included.
- tt7904182: about 2
- tt8198494: about 1
- tt9034308: about 1
- tt9256664: about 1
- tt9612136: about 2
