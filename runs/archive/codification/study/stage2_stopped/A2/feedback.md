# Feedback, agent A2 (stage 2)

Works: tt0007558 *Where Are My Children?*, tt0059914 *The Wild, Wild Planet*, tt0694233 *Sapphire & Steel* Assignment Five Part 3, tt4421578 *Containment*, tt0104756 *Lorenzo's Oil*, tt0119177 *GATTACA*, tt0289043 *28 Days Later*, tt0840304 *Ice Spiders*, tt1318514 *Rise of the Planet of the Apes*, tt1630029 *Avatar: The Way of Water*.

## 1. Per work

- **Where Are My Children? (1916).** Hardest. The stage 1 ruling keeps the abortions off the thread, and the only source for a eugenic reading of the abortions is a critic ("Some critics and scholars argue that the film frames abortion in ... eugenic terms"), which the evidence rules forbid. What is left is 3 actions (Homer's argument for birth control, his prosecution, the film's own didactic insert on "good or bad breeding"). The film's story, its ending, and its central character (Edith) are not in the coding at all. The portrayal comes out neutral and the heredity stance hereditarian.
- **The Wild, Wild Planet.** The dossier itself says the plot is confused. It does not link the abductions and the miniaturization to the "genetically perfect, immortal race". It was hard to decide whether the abductions are genetic and what the planned grafting is (use? create?). Nurmi's fate is not stated.
- **Sapphire & Steel, Part 3.** The unit is one episode, but the resolution is only in a whole-story sentence, so I used it. The agent of the fire that kills McDee is not stated, and "time itself" has to be an intentional agent. I also had to decide whether McDee's product is a vaccine or a lethal strain.
- **Containment.** A 13-episode series, but the dossier covers mostly episode 12. The cover-up has many speech acts. Lommers' press conference both reveals the lab origin and frames Cannerts, so it splits between reveal, conceal and damage ("frames" is listed under damage).
- **Lorenzo's Oil.** The coding is easy, but the derivation is empty. Everything the film praises is non-genetic therapy (direction 0), so the portrayal is neutral. The consent rule ("the agent is never the proxy") makes the parents' treatment of their own son `no_one`.
- **GATTACA.** Rich. The contests of "chicken" are the film's test of its idea, and no act fits them. I used `discover` (testing what a body can do) with the idea as topic and purpose `prove`. The registry and selection regime has no participant, so `practice_at_end` cannot record that it continues. 17 actions.
- **28 Days Later.** The dossier says the virus is not stated to be engineered. The pathogen rules (S1 e; contagion as `modify`) still pull the whole survival plot onto the thread (16 actions). The portrayal derivation is decided by one act, the activists' release, condemned, which makes the film *positive* about genetics.
- **Ice Spiders.** Straightforward. Missing purpose for breeding an animal to yield a material (silk for armour). It is unclear whether "accelerated growth" is genetic.
- **Rise of the Planet of the Apes.** Many maker–product acts and ends of stories, all protected by S8, so I reached 22 actions. Hard calls: whether the drug test is `modify` or `use`, Franklin's accidental death (an outcome of the work or a damage by the virus), and Caesar's enhancement of the apes (a product's act: direction 0).
- **Avatar: The Way of Water.** Genetics is a subplot (the recombinants, Kiri's IVF birth, the children mocked for human traits). There is no `affiliation` for a clan chief. Kiri's making has no agent. The codebook's own example (destroying recombinants is −1) applied cleanly.

## 2. Rules that were unclear, contradictory or interpreted

1. **§4 `argue` direction against the hereditarian exception** (3_judgements.md §4). An idea that "proposes doing or using ... selection" has +1, but ideas of claim mind or group have 0. A didactic case for eugenic breeding (*Where Are My Children?*) is both. I chose 0, which makes the film neutral. With +1 it would be positive, which fits rule 5 (the makers' perspective) better.
2. **§2.7 "the agent and its instigator are never the proxy for their own act".** Written for owners experimenting on animals, it makes parents who treat their own child `no_one` ("nobody with standing decided"). That reads as missing consent, which is false for *Lorenzo's Oil*.
3. **§2.2 accident against the pathogen-as-agent rule.** "An accident is an intentional act with an unforeseen outcome, coded on that act" puts Franklin's death (*Rise*) and Burns's infection (*Containment*) on the scientist's act. "For a contagion the pathogen is the agent" would make them damages by the virus. The two rules give different codings of the same event.
4. **§2.3 release of an organism against S5.** The exposed population's outcomes go "on that act" (the `free`), but when the released spiders or infected hunt, S5 makes a new action. I put the deaths on the new action and left the exposed with no outcome on the `free`.
5. **Stance on `argue` with a practice topic.** `stance` exists only for idea topics (§2.5), but the portrayal direction for `argue` is stance × idea. Marks urging that the spiders be kept alive, and the scientists urging clinical trials, have no stance and no rule.
6. **S1 (e) pathogen works when the pathogen is not stated to be genetic.** With §2.3 step 2 ("even if no genetic mechanism is named"), *28 Days Later* is coded as a genetics work throughout, although the dossier says nothing about the virus being engineered.
7. **Units and whole-story evidence.** An episode that is one part of a serial (*Sapphire & Steel*) has no resolution of its own. The documents do not say whether the coder may use facts the dossier gives for the whole story.
8. **`agency` has no `not_stated`.** It is needed whenever `agent` is `not_stated` (the fire, the IVF of Kiri, the birth test in *GATTACA*). I used the general sentinel.
9. **`practice_at_end` needs a participant, but §1.2 creates a practice participant only "when something is done to it as a whole".** *GATTACA*'s regime has no such act, so its continuation cannot be recorded (I pointed the entry at the in-valids, which is wrong).
10. **"Acts of a product: 0" (§4)** also covers an intelligent product that performs a genetic act on others (Caesar enhancing the apes). With the act counted as genetic, *Rise* would be mixed, not negative.
11. **Expression on a product's unintended side effects** (*Ice Spiders*' hunger, McDee's strain). I coded `partly` and `contrary`; the definition speaks only of the predicted trait.

## 3. Vocabularies

- **Missing:**
  - purpose `material` (breeding a being to yield a substance: silk, venom, enzymes; *Ice Spiders*);
  - affiliation `community` (a clan or tribe with its own chief; *Avatar*);
  - an act, or a rule, for a **contest or trial by deed** that tests an idea (*GATTACA*'s swims). I used `discover`; `damage` and `argue` were worse;
  - a way to name a practice in `practice_at_end` without a practice participant.
- **Hard to tell apart:**
  - `conceal` against `damage` for a public lie that frames someone;
  - `care` against `use` for an untested treatment given by lay people (*Lorenzo's Oil*);
  - `confine` against `use` for a hostage kept for information (Spider);
  - `expertise` `lay` for a professional who fits no listed value (a navigator, a teacher);
  - `variant_origin` for selected embryos (`inherited`, although the selection is an intervention).
- **Never used in my 10 works:**
  - acts `rule` and `prevent`;
  - techniques `swap`, `upbringing`, `recombination`, `evolution`, `spontaneous`;
  - purposes `spare_parts`, `food`, `spectacle`, `reform`;
  - motives `wealth` and `power` (never stated as motives);
  - `scientist_ethics` `conflicted` (used once).

## 4. What the coding misses or records uselessly

- **The portrayal of non-genetic science on genetic diseases.** *Lorenzo's Oil* is about lay people against cautious medical science, and its portrayal is neutral by rule. The coding records the conflict (`argue` by the scientists, condemned) but gives it no direction. It is the main view of science in the film.
- **The pathogen film as a genetics film.** In *28 Days Later* the derivation hangs on the activists' release (direction −1, condemned → positive). With few directed acts, a single act decides the tier; a minimum count, or a "too thin to derive" value, would be more honest.
- **The main story of works whose genetics is a frame.** *Where Are My Children?* and *Avatar* lose their central story to the thread rule. That is right for the genetics question, but then the judgement and the tension analysis miss what the work is about. The central-conflict sentence is the only place it survives.
- **Useless or nearly so:** `defies` on most non-genetic acts (almost always `none`); `instigator` (mostly `none`); outcome `foresight` on acts with an agent `not_stated`; `gender` (never applies). The five portrayal traits were almost always `not_stated`, even with label coding. Only the "mad scientist" and "insane" labels filled anything.

## 5. central_conflict first

Easy and quick (one reading each). The coding did not make me want to change the facts in any sentence. Two sentences contain my own framing words: "corporate greed" for *Rise* and "time itself tries to keep him alive" for *Sapphire & Steel* (the dossier says time tries to doom mankind). Writing first exposes such inferences, which is useful. For *Where Are My Children?* the sentence is the only record of what the film is about, because the coding cannot hold it.

## 6. Changes I would make, ranked

1. Resolve the §4 contradiction between `argue` for an idea proposing selection (+1) and the 0 for claim mind or group ideas. For example: an idea that proposes eugenic selection takes +1 whatever its claim.
2. Give the derivation a floor: when the deciding tier has fewer than two directed and judged acts, report `thin` (or neutral) rather than positive or negative (*28 Days Later*).
3. Decide whether non-genetic research on a genetic disease (and the lay-versus-expert conflict around it) enters the portrayal (*Lorenzo's Oil*).
4. Fix the consent rule for parents and guardians who are the agents (`proxy` when the agent is the patient's guardian and acts for the patient's benefit).
5. Add a way to record a practice's fate without acting on it as a whole, and add `agency: not_stated`.
6. State one rule for accidental infections: either the act the accident happens in, or the pathogen as agent.
7. Add purpose `material`, affiliation `community`, and a rule for contests that test an idea.
8. For pathogen works whose pathogen is not stated to be genetic, limit S1 (e) or code them as `subplot` with fewer acts. S8 is routinely exceeded when every new infection that ends a story must be kept.
9. Say whether an episode that is one part of a serial may use the serial's resolution.

## 7. Time and effort

- Most of the effort went into segmentation: GATTACA and Rise, choosing which acts to merge under S8 while keeping the protected ones. Next came assigning portrayal directions, which needs a reading of §4 for each act: product acts, others ending a threat, argue with practice topics, cover-ups by sponsors.
- Then the patient lists and consent per patient. The fact slots for non-genetic acts (`defies`, `beneficiary`, `instigator`) are many and add little.
- Writing the doubts took about a quarter of the time, and they are the most informative part.
- The two shortest dossiers (Sapphire & Steel, Containment) were quick to read but slow to code, because their evidence is dialogue from one episode.
