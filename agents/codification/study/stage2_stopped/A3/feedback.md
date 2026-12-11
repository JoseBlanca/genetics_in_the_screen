# Feedback, agent A3 (stage 2)

Works: tt0008273 *Married in Name Only*, tt0394905 *Miri*, tt0083658 *Blade Runner*, tt0708806 "The Masterpiece Society", tt0119567 *The Lost World*, tt0318913 *TMNT* (2003 series), tt0993807 *Boston Legal* "Indecent Proposals", tt1598778 *Contagion*, tt5361182 *Elementary* "Hounded", tt18413900 *Mutant Ghost Wargirl*.

## 1. Per work: what was hard

- **Married in Name Only.** The whole judgement turns on one fact-coding choice: is hereditary insanity `claim: health` or `mind`? With `health` the idea drops out of `heredity_stance` and a 1917 eugenic melodrama comes out `unmarked`. I also had no role for the children who are never born: a `prevent` has no patient role for them (they are neither `product` nor `affected`). And the consent key makes the would-be parents `no_one` for their own unborn children, because an agent can never be a proxy.
- **Miri.** The plague is an unintended product of a `modify`, but `product` only fits create/transmit, so it has no slot. Whether Spock reading the old records counts as "+1 knowledge" decides between negative and mixed. A vaccine is a `create` (so genetic), but its technique is none and its direction is 0.
- **Blade Runner.** The codebook's own example (Deckard, `kind: contested`, human or replicant) cannot be coded: replicants have no kind other than `human`. I moved the ambiguity to `origin: contested`. The film condemns the ban on replicants. Read as "ending a threat from their making" (−1), that condemnation counts *for* genetics (+1). Killing Zhora for what she is gives `fate_earned: yes` ("nature"). At 19 actions it is over the S8 target.
- **The Masterpiece Society.** The eugenic ideal is both a `group` (hereditarian) idea, which has direction 0, and an idea that proposes selection, which has direction +1. §4 gives no precedence. Arguments whose topic is a *practice* (Benbeck, Conor) fall outside the "stance × idea" rule. The key event (La Forge's VISOR saves the colony) is not genetic. It gets in only through S8's "tests of an idea the work is built to test".
- **The Lost World.** No genetics is done in the film. Its negative portrayal comes from a dozen acts "for or against the products" (capturing, freeing, protecting the animals). Every one is −1, so the result is overwhelming but rests on non-genetic acts. Many deaths, each ending someone's story, push it to 17 actions.
- **TMNT.** A 155-episode series with a two-season genetic arc and no stated resolution (`thin`). Consciousness transfer into a clone body has no act or relation: `continues` says A stands for B, but here A *is* B.
- **Boston Legal.** The episode is a debate. Claims made in court (harm to clones and surrogates) are not facts, so I recorded them only as `argue` acts plus an idea. The industry's conduct (labelling, the food supply) drives the negative result, while the technology itself is contested. Lawyers have no `expertise` value.
- **Contagion.** A natural new virus has no act (`create` requires design or technique; I used `create` with agent none and technique recombination). Nearly all the science is vaccine work, which gets direction 0 as non-genetic therapy. The positive portrayal rests on two acts, one of them (finding a cell culture) not genetic.
- **Elementary "Hounded".** The dossier contradicts itself: the war dog "never got beyond concept art" in the synopsis, but "every attempt ended up stillborn or nonviable" in the dialogue. Cornwall carries one jellyfish gene and the story calls him a "chimera of two species": the hybrid rule says one transgene is not enough. Holmes's sarcasm is the clearest cue, but reading it needs interpretation.
- **Mutant Ghost Wargirl.** The dossier is a single review with no ending (`thin`). Easy to code, with little to judge.

## 2. Rules that were unclear or contradictory

1. **`kind` for made humans** (2_facts §1.1): the Deckard example is uncodable with the listed values (see above).
2. **Direction of eugenic ideas** (3_judgements §4): `claim: group` ideas get 0 as hereditarian, but ideas proposing selection get +1. A eugenic ideal is both.
3. **`argue` with a practice as topic** (3_judgements §4; 2_facts §2.6 allows practices as topics): `stance` applies only to ideas, so the direction rule has nothing to multiply.
4. **"Knowledge gained by them" (+1)**: unclear whether it covers knowledge *about* an intervention that exposes its harm (Miri), or a diagnosis of a pathogen (TMNT, Contagion). This one reading flips Miri from negative to mixed.
5. **Acts by others against products** (§4, stage 1b): a ban that is both persecution and threat-ending (Blade Runner) is undecided. When the work condemns such an act, the persecution of made beings counts in favour of genetics. I think a condemned act against products by others should go to `identity_stance`, never to `science_valence`.
6. **The vaccine problem**: §2.3 lists "a vaccine made in a lab" under `create`, making it a genetic act, but §4 gives non-genetic therapy direction 0, and §2.5 then asks for a technique (`none`). Pathogen films (Miri, Contagion) end up with their central scientific achievement at direction 0.
7. **`fate_earned` "or nature"**: a being killed *for* what it is (a replicant retired) is "earned by nature". That collides with what earned means, and it differs from Rhoda, whose evil nature produces her acts.
8. **Agent `not_stated`**: the agency, purpose and defies rules assume an agency value; for "he learns he was adopted" (who told him?) I had to use sentinels everywhere.
9. **`regime`**: the test (secret → one project → ordinary) does not fit eugenics without technology (a social norm: Married in Name Only), or a single corporation whose products are a whole economy (Blade Runner, exceptional or normalised?).
10. **Consent for the agents' own unborn children**: "the agent is never the proxy for their own act" gives `no_one` for parents forgoing children.

## 3. Vocabularies

- **Missing**: `kind` or `origin` for a made human (replicant); `motive` reputation/shame (Married in Name Only) and conscience (Roland in *The Lost World*); `purpose` autonomy (Picard: "their right to free will"); `expertise` legal (lawyers) and engineer (La Forge); `trait` dependency/kill switch (the lysine contingency); an act for natural emergence of a pathogen; a relation for a mind in a new body (`inhabits`); a general blood-relative relation (`relative_of`); a patient role for beings prevented from existing.
- **Never used by me**: `transmit`, `substitute`, `raise`, `proxy`, `proxy_deceived`, `swap`, `upbringing`, `spontaneous`, `evolution`, `sexuality`, `sex` (trait), `intersex`, `gender` values, `method: rigorous/intuitive`, `life_outside_work` values (all `not_stated`; the dossiers almost never say).
- **Hard to tell apart**: `health` vs `mind` for mental illness; `protect` vs `contain` (a dinosaur returned to a hold); `confine` vs `use` (an animal held as bait); `damage` vs `use` for theft (Miri's communicators); `free` vs `care` (rescuing an injured infant from a trap).

## 4. What the coding misses or records uselessly

- **Misses**: the genre's own frame in pathogen and action films. The portrayal of *Contagion* (heroic public-health science) is barely visible, because its science is vaccine work at direction 0. In *The Lost World*, which does no genetics, the negative result comes from acts for or against the products, which measure attitudes to exploitation, not to genetics. Counting acts equally also lets long films with many similar acts (six capture/free/contain acts) dominate.
- **Misses**: irony and comic register (Holmes's sarcasm; the comic judge). The facts cannot hold them; only the judgements can.
- **Useless or near-useless here**: `life_outside_work`, `method` and most portrayal traits stay `not_stated` in plot-only dossiers. `expression` is rarely decidable for backstory makings. `access` is almost always `not_applicable` or `not_stated`.

## 5. central_conflict first

Easy, and it took under a minute per work. The coding did not make me want to change any sentence. *Married in Name Only*'s sentence ("duty not to pass on the madness") anticipated the endorsement I later inferred. *Elementary*'s "no real conflict over genetics" matched the false-lead coding. For *The Lost World*, my sentence (exploitation versus protection of the animals) is not about genetics at all, which supports the doubt above that its negative portrayal is about exploitation.

## 6. Changes I would make, ranked

1. Send every act by *others* on made beings (bans, retirements, captures, rescues, protection) to `identity_stance` or a separate "attitude to products" value, never to `science_valence`. As things stand, Blade Runner's condemned ban counts *for* genetics and *The Lost World*'s rescues count *against* it.
2. Settle the vaccine/therapy case: either take vaccines out of `create` (make them `care`), or give scientific work against a pathogen a direction, so that pathogen films can be read.
3. Fix `kind`/`origin` for made humans, and make the Deckard example codable.
4. Give one precedence rule for ideas that are both hereditarian and proposals of selection (eugenic ideals), and a direction rule for `argue` on a practice.
5. Define "knowledge gained by them" (+1) narrowly: knowledge produced *by* genetic work, not knowledge *about* it.
6. Clarify `fate_earned` for fates suffered *because of* one's made or inherited nature (suggest `no`, with the nature recorded elsewhere).
7. Add the missing terms in §3, at least: reputation and conscience motives, legal expertise, a role for prevented beings.
8. Let `regime` have a value or a note for eugenic social norms with no technology.

## 7. Time and effort

The fact coding took most of the work, about 70%. Most of that went into segmentation and the evidence quotes for the long films (*Blade Runner*, *Contagion*, *The Lost World*, 17–19 actions each), and into deciding which non-genetic plot acts are on the thread (S1 c, S8). The judgements were quicker. The derived portrayal took real thought only where a direction rule was ambiguous (Miri, *Blade Runner*, "The Masterpiece Society"). Thin dossiers (*TMNT*, *Mutant Ghost Wargirl*, *Boston Legal*) were fast.
