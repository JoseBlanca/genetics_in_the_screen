# Feedback, agent A1 (stage 2)

## 1. Per work

- **The Escape (1914)**, tt0003890. No genetic act at all: a eugenic prologue, then a family melodrama. The only way into the thread was the two ideas (eugenic breeding; inborn character corrupted by upbringing), so I had to decide which family events "test" them. S1 left out the McGee and Jennie half of the film, which is probably what the prologue's eugenics is about. The whole positive portrayal rests on one `argue` by `the_work`.
- **Dobie Gillis, "It Takes Two" (1959)**, tt0901230. Easy to follow, hard to fit. A girl refusing a boyfriend because of his father's genes falls under the "forgoing children" `prevent` rule (step 1), though the act is a break-up. The rule has no role for the never-conceived children, and consent for a refused partner is odd. Dobie's lie and staged "kind father" is an evasion of a hereditary judgement (−1), but `by_heredity` is defined on the patient's inheritance, not the agent's.
- **Mork & Mindy, "Mindy, Mindy, Mindy" (1981)**, tt0651211. Clear facts. The derived portrayal comes out **mixed** because the maker's switching off of the failed copies counts +1 (the maker-damages-product rule) and the work endorses it as a necessity. My reading is negative. It hinges on whether Mork, who asked for the copy and handed over the clamp, is "maker" or "others".
- **Ten Zan (1988)**, tt0254814. Thin dossier: no fates, and the hiring is contradictory (the villain hires the heroes). Only 3 actions. The henchman rule merged Jason's kidnappings into Larson's experiment.
- **Stargate SG-1 (1997–2007)**, tt0118480. The hardest work. One continuing genetic arc (the Asgard) and a dozen unrelated genetic episodes. The unit rule only knows "one continuing story" or "anthology". I coded 22 actions (target 15) and still dropped several episodes. The minimum set requires judging 15 protagonists and antagonists. One portrayal value for ten seasons hides any change across the series.
- **Lilo & Stitch (2002)**, tt0275847. The facts were easy. The portrayal was hard: the rule gives **negative** (illegal making, conviction), while the film is about family and redeems its maker. Condemning Gantu for endangering Lilo counts +1 for genetics (others confining the product), which says nothing about genetics. Lilo's upbringing that counters Stitch's design has no clear direction.
- **Savage Planet (2007)**, tt0790746. Genetics is technobabble (a teleporter that "copies our DNA", "genetically mutated bears"). I coded it as `mention`, which left the film's real plot (Carlson's concealment and sabotage) out, yet the minimum set still requires judging Carlson. Whether the teleporter is a genetic practice decides between neutral and positive.
- **I'm Not Jesus Mommy (2010)**, tt1645774. Thin: no ending. Whether Kimberly is a gestational carrier is not stated. `identity_stance` is self-contradictory here: the work denies the copy is the person (person_defines by the letter) by making the copy soulless *because* it is a copy (origin_defines in spirit).
- **Assassin's Creed (2016)**, tt2094766. "Genetic memory" has no `trait` (I proposed `memory`). Ancestor-to-descendant has no relation (I proposed `genetic_ancestor_of`). The villain scientist's "heredity and crime" and the father's "it's in your blood" are one asserting idea, so `heredity_stance` comes out hereditarian although the work defeats the scientist who holds the idea.
- **The Witch: Part 2 (2022)**, tt13721828. Many deaths, so many S9 actions, most of them only loosely on the genetic thread. How and when the twins were engineered is not stated. The "power dose" may or may not be genetic. No act fits "gives an ally the means" (a tracker, a power dose). Who killed Yong-doo is not stated.

## 2. Unclear rules or rules I had to interpret

1. **Unit rule for series** (`1_foundations.md`, Units): there is no case for a series with one continuing arc plus many stand-alone genetic episodes (SG-1). Nor does it say whether the portrayal is one value or one per arc or season.
2. **Who is the "maker"** (`3_judgements.md` §4): the +1 for a maker's acts on its product fires on a co-maker or assistant cleaning up a failure (Mork) and on a maker acting as a bounty hunter (Jumba). The −1 for "others ending the threat" fires on a villain the work condemns for other reasons (Gantu), giving +1 to genetics. These rules make the portrayal depend on who did the act more than on what the work says about genetics.
3. **Plot-device clause** (§4): "no act of the practice shown" does not settle a technology that is shown working but is genetic only by its explanation (Savage Planet's teleporter).
4. **Direction of an upbringing that counters a made nature** (Lilo teaching Stitch): the rule gives +1 to eugenic upbringings and −1 to "reversing an alteration", and leaves this case to the analyst.
5. **`by_heredity` for made beings and for the agent's own heredity** (§2.4): it is defined by "what the patient inherits". Is a designed nature inherited? Does it cover an agent hiding their own heredity (Dobie)? Does it cover "to use" what someone inherits (taking Cal for his ancestor's memory), or only "to test, reproduce or counter"?
6. **The "forgoing children" `prevent`** (§2.3 step 1): a third party refusing a partner because of his heredity fits only roughly. The role table has no role for the beings kept from existing.
7. **`the_work` as agent**: no guidance on its agency, motive, beneficiary, or whether its `argue` can be judged other than endorsed.
8. **S11 versus the minimum set**: in a `mention` work, the antagonist's acts are off the thread, but the antagonist must still be judged.
9. **`identity_stance`** (§4): "condemns that a copy is the person" and "a made being is lesser" point opposite ways when a work denies the copy's identity by degrading it (I'm Not Jesus Mommy).
10. **`heredity_stance` with one idea voiced by both sides** (Assassin's Creed): the "one idea in asserting form" rule merges the villain's determinism and the hero's heritage.
11. **`practice_at_end` when no practice has a shown fate**: an empty list or a sentinel entry? I used an empty list.
12. **`time`**: no threshold between near and far future (2068 for a 2007 film).

## 3. Vocabularies

- **Missing terms:**
  - `trait`: `memory` (genetic memory; SG-1, Assassin's Creed).
  - Relations: `genetic_ancestor_of` (Aguilar and Cal); `maker_of` (Jumba and Stitch, once `works_under` ends).
  - `decided_by`: `personality` (Mork's moral) and `supernatural` (the soulless clone).
  - `motive`: `liberty` (Jumba hunts Stitch for early release).
  - An act for equipping an ally ("arm"; The Witch).
  - `expertise`: something for a teacher (Mr. Pomfritt).
  - `coding_basis`: a note for a mixed series.
- **Never used:** `transmit`, `substitute`, `halt`'s project-destruction sense (used once, as a mission), `gender`, `method` values (never filled), `life_outside_work` values, consent `proxy` and `proxy_deceived`, technique `selection`, `swap` and `recombination`, `register` `satirical`.
- **Hard to tell apart:**
  - `use` and `confine` for a captive used in experiments.
  - `damage` and `confine` for switching a made person off.
  - `create` and `modify` when a foetus is engineered in a mother abducted already pregnant.
  - `reveal` and `discover` when someone sees a person's character for themselves.
  - `raise` and `damage` for an abusive, corrupting father.

## 4. What the coding misses, and what seems useless

- **Misses:**
  - The main plot when it is off the genetic thread: Lilo & Stitch's custody story, Savage Planet's corporate cover-up, The Escape's second sister. The tensions of these works live there.
  - Genre and register barely enter the portrayal. A children's comedy redeeming its mad scientist comes out negative because its founding act is an illegal making.
  - For series, any change of view across seasons.
- **Useless or noisy:**
  - `defies`, `by_omission` and `beneficiary` on every minor action carry almost no information in these works.
  - The participant-trait grid on groups, organisations and populations is mostly `not_applicable`.
  - The minimum-set requirement to judge every antagonist of a long series.

## 5. `central_conflict`

It was easy and quick, written in a minute per work. The coding never made me want to change it. For SG-1 and Lilo & Stitch it named exactly the part of the story the genetic thread does not cover (the war; the custody threat). That is a useful signal of what S1 cuts. For The Escape I wrote a question ("stock or treatment"), which the coding later framed as two ideas. I did not change it.

## 6. Changes I would make, ranked

1. **Unit rule for mixed series:** code the continuing arc, plus one compact entry per genetic episode, with a portrayal per arc; or split such series into episode entries.
2. **Portrayal directions for acts on products:** apply the maker +1 only to acts done *as* maker (using, modifying, discarding the product), not to cleaning up or hunting on others' orders. Apply the "others ending the threat" −1 only when the work's judgement is about that threat, not about collateral harm to a bystander.
3. **Plot-device test:** "would the act change if the genetic explanation were removed?"; if not, direction 0.
4. **`by_heredity`:** extend it explicitly to engineered natures, to "to use what it inherits", and to an agent's own heredity.
5. **Add the proposed terms:** `memory` (trait), `genetic_ancestor_of`, `maker_of`.
6. **Separate in `heredity_stance`** an idea's use by a condemned character from its being borne out, or allow two ideas when the two sides mean different things by "inherited".
7. **Minimum set for serials:** limit it to recurring protagonists and antagonists of the genetic arcs.
8. **Fix the `identity_stance` definition** for "the copy is not the person because it is lesser".

## 7. Time and effort

The most work went to SG-1 (segmentation and choosing what to drop) and to the portrayal directions in Lilo & Stitch and Mork & Mindy, where the rule and my reading parted. Next came the doubts on act choice (prevent vs reject, use vs confine, create vs modify). The participant grids are mechanical but long; I filled the defaults with a script. The thin dossiers (Ten Zan, I'm Not Jesus Mommy) were quick but give little to judge.
