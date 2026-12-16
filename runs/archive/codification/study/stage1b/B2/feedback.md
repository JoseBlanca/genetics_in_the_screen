# Feedback, agent B2 (stage 1b)

Works: tt0076390 *My Daughter Hildegart*, tt0112634 *Carnosaur 2*, tt0660911 *NightMan* "Constant Craving",
tt0909690 *Men in Black: The Series* "The Take No Prisoners Syndrome", tt1630029 *Avatar: The Way of Water*.

## 1. Per work

- **My Daughter Hildegart.** The genetic act is a eugenic *conception* with no method stated, followed by
  an upbringing. Neither `transmit` (no inherited variant) nor `create` (no technique) fits cleanly. Origin
  `selected` rests on the dossier writer's "a form of selective breeding". The upbringing is the real
  instrument of the project, but it is not `by_heredity`, so it falls out of the genetic direction. The
  murder is the maker against its product only if Hildegart counts as a "product", and the codebook does
  not say whether a eugenically planned natural child is one. Aurora is the story's maker but not a
  scientist, so `scientist_ethics` and the scientist traits say nothing about her.
- **Carnosaur 2.** The dossier gives two contradictory origins (a biotech firm with fossil DNA vs a mad
  chicken-farm scientist with a dinosaur virus). There is no rule for contradictory sources within a
  dossier, so I took the English one. The genetics is one backstory reveal; the rest is a creature
  feature. Most of the work was coding deaths, and those deaths all carry direction 0.
- **NightMan.** The genetics is a gloss: a vampire's "DNA strand manipulation" cure. The hard parts were
  an unclear agent for Keith's death and for Volkov's destruction, whether a killing done to take DNA is
  `damage` or `use` (the key says `damage`), and what `trait` a change of *species* is (no term). The
  derived portrayal comes out **positive** because a sympathetic vampire's cure works and the villain
  kidnaps to stop it. That is a rule artefact more than a view of genetics.
- **MIB "Take No Prisoners".** A plot-device clone in a comic caper. It was easy to code, but the
  portrayal rule produces **negative** from two judgements (the villain made a clone; the hero beat it).
  Neither is a view of cloning. Dialogue quips about clones ("never as tough as the genuine article")
  tempt one to code ideas that the episode never tests.
- **Avatar: The Way of Water.** Segmentation was the main problem. Once the recombinant is created, the
  whole antagonist plot follows from it, and S1(c) cuts it after one step. The main antagonist's worst
  acts (the Tulkun slaughter, Neteyam's death) therefore stay out of the coding. Several slots were hard to
  code: hybrid status (avatars "cloned from human DNA"), whether a Na'vi-bodied "clone" `shares_genome_with`
  the human original, and Kiri's creation with no known agent.

## 2. Unclear or contradictory rules

1. **`after` for outcomes** (§2.8). The definition says "the `order` of the last action before it". The
   *Jurassic Park* example puts the visitors' deaths `after: 6`, the order of the action at which they die.
   These differ by one. I followed the example.
2. **`technique` on actions that are genetic only by `by_heredity`** (§2.5, stage-1 rule). These are a
   killing, a kidnapping, mocking, a threat. The rule says `not_stated` on genetic actions whose method is
   not given, but these acts have no genetic method at all. The *Bad Seed* example leaves technique
   omitted (= `not_applicable`). I used `not_applicable` and logged it each time.
3. **`by_heredity` is stretched by kinship.** Neytiri threatening Spider because he is Quaritch's son,
   Quaritch taking Spider because he is his son, Volkov kidnapping Frank because of his blood: all are
   "because of" lineage or genome. The flag then fires on ordinary leverage plots, and once it fires,
   consent must be coded on a mocking or a threat (§2.7), which is odd.
4. **Consent on `free`, `reject` and `accept`** that are not sex. They are excluded by §2.7 unless
   genetic, so the same act gets consent or not depending on `by_heredity`.
5. **`stance` when the topic of `argue` is a practice.** §2.5 defines stance only for idea topics, but a
   practice can be the topic (§2.6), and §4 needs the stance to compute the direction (Aurora defending
   her eugenic project).
6. **Portrayal directions not listed** (§4). These include a non-maker keeping a product for research
   (*Carnosaur 2*'s government), concealing a genetic programme (the reverse of "exposing a secret
   programme" is not stated), and a killing done to obtain DNA for a modification (*NightMan*). I had to
   invent each sign; see the doubts.
7. **Contradictory sources inside one dossier.** There is no rule. *Carnosaur 2* has two incompatible
   origins of the creatures.
8. **S1(c) "one step"** makes the antagonist's harms invisible when the antagonist is a product (*Avatar*).
   The minimum set (§3.1) is defined over coded actions, so the main villain's judged harms are only the
   few that happen to be one step from the creation.
9. **`narrative_role` of a guest antagonist who turns** (Erica). The role change exists, but the
   minimum set depends on the role at the time of each action, which §3.1 does not say.

## 3. Vocabularies

- **Missing:** a `trait` value `species` (what kind of being: vampire to human, a human-Na'vi mix;
  *NightMan*); a motive `freedom` (escaping another's control; Erica; `self_preservation` is about
  survival); a technique for a natural conception planned for eugenic ends with no partner choice stated
  (*Hildegart*); a `genetic_status` or change for a being *restored* to its species (Erica made "fully
  human again"); a `contested` value for `mental_state` (the film "questions whether Aurora was mad or
  logical").
- **Never used:** `gender`, `access` values (all `not_applicable`), `expression: contrary`, `defies: refusal`,
  `decided_by: chance`, `scientist_ethics: scrupulous/conflicted`.
- **Hard to tell apart:** `use` vs `confine` for keeping eggs "for analysis"; `create` vs `transmit` for
  a planned natural conception; purpose `preserve` vs `control` for a maker killing her creation "rather
  than lose control of it"; `time: far_future` vs `other_world` (Pandora); `social_axis: race_ethnicity`
  vs `minority_allegory` (mixed Na'vi-human children mocked).

## 4. What the coding misses, and what seems useless

- **Weight of the genetic content.** The portrayal rule gives the same weight to a plot-device clone
  (MIB), a pseudo-scientific gloss (NightMan) and a work about eugenics (*Hildegart*). Two incidental
  judgements decide `science_valence` in the first two. `prominence` exists in the context but does not
  enter the portrayal. For works with `subplot` and a gloss, the derived value is mostly noise. A rule
  that returns `neutral` when the top tier holds two elements or fewer and prominence is not
  `plot_theme` would be worth testing.
- **Creature features.** Most coded actions are creature kills (direction 0) and hero kills of the
  creatures (direction −1 endorsed). The second will always make such works negative, whatever their
  stance on the science. That may be right (the site's view of creature features), but it is decided by
  genre, not by any view of genetics.
- **The rearing-vs-genetic bond theme** (*Avatar*: Spider chooses his rearing family over his recombinant
  genetic father; Kiri) is recorded only as relation judgements and an `identity_stance`. There is no
  slot for "the work values the rearing bond over the genetic one", which recurs in the corpus.
- **Useless here:** portrayal traits for most characters (the dossiers give no labels for them); the
  `access` slot in works without a market.

## 5. central_conflict

Writing it first was easy for all five; the dossiers' synopses make the conflict plain. The coding did
not make me want to change any of them. If anything, for *Avatar* it showed that the genetic content
(recombinant, hybrid traits) is peripheral to the conflict I wrote, and that is the honest reading. For
*Hildegart* my sentence ("kills her rather than lose her creation") matches the coding exactly. That may
be because the dossier itself frames it that way.

## 6. Changes I would make, ranked

1. **Damp the portrayal for incidental genetics.** Let `prominence` or the size of the top tier gate it
   (a minimum weight before a sign is given), so that plot-device clones and glosses come out `neutral`.
2. **Complete the §4 direction list** with the cases above: non-maker use of a product for research,
   concealing a programme, acts done to obtain genetic material.
3. **Fix the `after` contradiction** between the definition and the *Jurassic Park* example.
4. **Narrow `by_heredity`** to acts where the inherited trait itself, not a kinship tie used as leverage,
   is the reason, or add a separate flag for kinship acts. Exempt by-heredity acts from consent unless they
   touch the body.
5. **Settle `technique`** for by-heredity-only actions (`not_applicable`) and `stance` for practice topics.
6. **Add a rule for contradictory dossier sources** (code the source the dossier's synopsis follows, and
   log the other).
7. **Add a trait value `species` and a motive `freedom`.**
8. **For product antagonists,** let S1(c) follow the product's harms to named participants when the
   product is an antagonist. Otherwise the minimum set misses the villain's main acts.

## 7. Time and effort

Most of the effort went to segmentation decisions (what is on the thread in *Avatar* and *Carnosaur 2*),
and to the per-action slots that the stage-1 rules made obligatory everywhere (`defies`, `beneficiary`,
`by_omission`, consent on by-heredity acts). The judgements were quick once the facts were coded. The
direction table was the slowest part of them, because of the missing cases.
