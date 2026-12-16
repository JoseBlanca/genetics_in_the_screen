# Feedback, agent A3 (stage 2)

## 1. Per work

- **tt0008273 Married in Name Only (1917).** The genetic "fact" (Robert carries hereditary insanity) is a belief that turns out false. `genetic_status` records what a being is, not what the story believes it is, so I coded `none`. The direction of the happy ending (action 6: the couple reproduce now that heredity is clean) decides the portrayal on its own. +1 (the eugenic rule obeyed) gives positive; −1 (the barrier escaped) would give negative. Derived positive, reading mixed.
- **tt0394905 Miri.** The "life-extension experiment" is not said to be genetic: I coded `modify`/`unexplained`. The plague is a by-product of the experiment, and no `origin` value fits it. The vaccine is a `create` (a lab-made product, so genetic by definition), but its direction is 0 because it is "therapy that does not alter genes". I had to keep that consistent with Contagion.
- **tt0083658 Blade Runner.** Kind of replicants: the codebook's own example lists Deckard's candidates as `human`/`machine`, but the dossier says bio-engineered humans. I coded `human` with origin `engineered`, and Deckard with origin `contested`; `knows_origin` has no `contested` value. The film had 21 actions: the protected classes (maker-product acts, ends of stories, the origin reveal) alone exceed 15.
- **tt0708806 The Masterpiece Society.** This was easy to code. Letting colonists leave has no good act: I used `free`. Conor "stays to rebuild" has no act. The contrasted-societies rule forced a Federation regime that the dossier never describes.
- **tt0119567 The Lost World.** No genetic act happens in the plot. The whole thread (capture, release, attacks) comes in only through S1(b)/(c). Ousting Hammond is `reject`, not the "loss of control" `use`, because the company, not a product, is taken.
- **tt0318913 TMNT (2003).** Should a 155-episode series with a dossier of one paragraph be coded in units? I coded one arc and marked it thin. The clone bodies used for consciousness transfer clash with "every copy is a participant of its own". For the staged alien invasion (a hoax plus a release) I found no purpose term.
- **tt0993807 Boston Legal "Indecent Proposals".** A judge ruling on a practice: `rule` needs a patient, and only `topic` fits a practice. The outcomes of cloning (harms to clones and surrogates) are one side's claims in court, not story facts, and there is no way to mark them as disputed.
- **tt1598778 Contagion.** S1(e) lets in many non-genetic acts (I coded 18). The dossier contradicts itself on where Beth was infected (Chicago or the chef in Macau). Natural recombination as a `create` with agent `none` clashes with create's definition ("by design or technique").
- **tt5361182 Elementary "Hounded".** Genetics is a false lead, so most coded acts are thin. "Hidden relative" (degree not stated) has no relation term. Whether the murder belongs on the thread at all is unclear.
- **tt18413900 Mutant Ghost Wargirl.** The dossier comes from one review and has no ending. Coding was quick, and everything is a guess about sides.

## 2. Rules that were unclear or that I had to interpret

- **§2.7 / §2.8 foresight** has no `not_stated`. Every intentional outcome must claim intended, foreseen or unforeseen even when the dossier is silent (Married in Name Only, action 1).
- **§2.4 `expression`** has no `not_applicable` for agentless or accidental modifications (the mutagen in TMNT, the natural virus in Contagion). I used `not_shown`.
- **`mind`, `knows_origin`, `regime`** have no `not_stated`. Principle 6 says every slot can take one, but the slot lists do not show it. I used `not_stated` in `knows_origin` anyway, and was forced to guess `mind` (TMNT alien clones) and `regime` (Miri).
- **§2.3 create vs natural recombination.** The key sends any new being to `create`, but the definition says "by design or technique".
- **§3 S9 versus the codebook example of Roy's death.** The example puts it as an `after` outcome of the `create`. The minimum set then has to treat a backstory `create` as "the action that ends a participant's story", which is odd for fates: `fate_earned` on action 1.
- **Vaccines.** §2.3 makes a lab vaccine a `create` (genetic), but §4 gives therapy that does not alter genes direction 0. The worked reading "a biotechnology that ends a pandemic portrays the science as the rescuer" pulls the other way. This decides Miri and Contagion. I gave 0 to the vaccine in both, and Contagion is positive only through the genetic identification and the research.
- **The contrasted-societies rule** (§5) forces a value for a society the dossier does not describe.
- **S8 targets** are exceeded whenever a film has several protected endings (Blade Runner 21, Lost World 19, Contagion 18).
- **`by_heredity` for acts against made beings because of what they are** (Blade Runner: retiring replicants; Wargirl: hunting the escaped mutant). C5 makes them genetic, so these ordinary killings and hunts end up on the genetic thread.
- **Topics.** `rule` and `halt` on a practice need a patient role; I used `topic` once and `affected` once.

## 3. Vocabularies

- **Missing:**
  - foresight `not_stated`;
  - origin for an unintended by-product (the Miri plague);
  - purpose `enforce` (carrying out a ban: the blade runners), `deceive` (a staged hoax), and freedom for another person (Picard urging that the colonists may leave);
  - relation `kin_of` (relative of unstated degree);
  - a way to mark an outcome as a disputed claim (Boston Legal);
  - `knows_origin: contested`;
  - an act for "stays to rebuild" or preserving a project (there is only `halt` in the work branch).
- **Never used:** `transmit`, `substitute`, `raise`, `selected` origin, `proxy_deceived`, `swap`, `upbringing`.
- **Hard to tell apart:**
  - `punish`, `protect` and `control` for enforcing a law;
  - `mastery` and `spare_parts` for clone bodies to live in;
  - `trait` `disease` and `behaviour` for hereditary insanity (C6 settles the idea's `claim`, not the action's `trait`);
  - `near_future` and `far_future` (no boundary: 2077 seen from 2022).

## 4. What the coding misses or records uselessly

- **One element can decide the portrayal.** In works with few genetic acts, one element's direction decides it. Married in Name Only flips between positive and negative on action 6 alone. The derivation needs a minimum weight, or the analyst reading should carry more weight there.
- **Contested claims are coded as facts.** Facts asserted by one side and disputed by the other (cloned meat's harms) get coded as outcomes or not at all.
- **False leads have no place.** Works where genetics is a red herring (Elementary) get coded acts that carry no story weight. A context value such as `false_lead` would help clustering.
- **Low-value bookkeeping.** Relations of membership in a landing party and `defies` on non-genetic acts cost time and seem of little use for the objectives.

## 5. central_conflict

It was easy to write first. Nothing in the coding made me want to change it. For Elementary I wrote "no conflict over genetics", which the coding confirmed. For Married in Name Only the coding showed the conflict is also about obeying a eugenic duty, which my sentence frames as shame against family life. I would keep it.

## 6. Changes I would make, ranked

1. Add `not_stated` to foresight, and show the sentinels explicitly in every slot list (`mind`, `knows_origin`, `regime`, `expression`).
2. Settle vaccines and non-genetic therapies made in labs: either they are not `create`, or the §4 worked readings say one thing about them.
3. Guard the derivation against single-element decisions (a minimum number of non-zero elements before a tier decides).
4. Give a rule for when the backstory `create` counts as the end of a product's story (S9 with `after` outcomes).
5. Add `enforce` and `deceive` purposes, `kin_of`, and a by-product origin.
6. Raise or drop the S8 target for films with many protected endings.

## 7. Time and effort

Fact coding took about two thirds of the work: Blade Runner, Contagion and Lost World most of all, because of segmentation and the many participants. Within it, the per-action slot bookkeeping took longest (beneficiary, defies, consent, foresight on every outcome). The judgements were quicker; the directions were the hard part, especially vaccines and the eugenic ending of Married in Name Only.
