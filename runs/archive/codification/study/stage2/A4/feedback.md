# Feedback, agent A4 (stage 2)

## 1. Per work

- **tt0160056 The Black Stork.** The central eugenic act fits the rule "help declined" (`care`, `stopped`), but its point is to stop the child having *descendants* (the five disabled children of the vision). That aim has no slot: a declined care cannot have `prevented` patients, and a separate `prevent` would double-code the act. The `transmit` is also doubtful: the film says defects are hereditary, but the dossier never says the baby inherited them. Many dossier sentences are about the real Haiselden case, and they had to be screened out.
- **tt0598217 Hawaii Five-O, Three Dead Cows Part I.** Part II has no dossier, but this dossier reports Part II's ending, and I used it (C17). Kline's "subconscious sabotage" did not fit any `agency` value (I chose `instinctive`, with motive `drive`, which reads badly for a human). The dossier blurs whether the strain was made before or after the army hired him, so I coded two `create`s.
- **tt0083959 Forbidden World.** It was hard to tell whether the creature's rapid mutation is a separate `modify` (agent `none`) or only the `expression: contrary` of the making. Its way of killing (injected DNA dissolving the victim) is a `modify` under decision key step 2, although the story is a predator killing. Most crew fates are "implied" only.
- **tt0708767 Rightful Heir.** The memory programming of the clone fits `raise` only loosely. A duel to test whether the clone is Kahless became `by_heredity: yes` only by a stretch. In the derived values, one `condemned` concealment decides `science_valence` negative, while the episode is about faith and legitimacy and is neutral to me.
- **tt0130423 The Third Twin.** There are many characters, and the dossier is untagged (one Spanish source), so no portrayal-trait labels could be used. The test of the idea (the clones' crimes against Steve's good upbringing) is told only as a backstory summary. "Jones's own clones" is ambiguous.
- **tt0345061 Code 46.** The engineered "bio-conditioning virus" and the "empathy virus" alter behaviour, not genes. Is the conditioning `prevent` (it stops her reproducing with William) or `damage` (mind)? Is the forgery of papeles `by_heredity`? The dossier's sources contradict each other on whether William and Maria are clones (`genetic_status` has no `contested`).
- **tt1232285 Eureka, "What About Bob?".** The jealous sabotage that accidentally mutates people needed C9 (an accidental effect is an outcome of the act in which it happens), so it is a `modify` with purpose `control`. That was easy once C9 was applied, but it is odd to call jealousy-driven poisoning a genetic modification.
- **tt1706680 Seeds of Destruction.** The dossier is one review written as a genre formula ("a villain or officious official", "a plan to defeat it"). Who obstructs and who defeats the plant is not said. No `purpose` term fits "plants that absorb toxins" (proposal below).
- **tt5376432 Scorpion.** Easy: the genetics is a McGuffin. The question was `by_heredity` on the `create` of an ethnically targeted weapon: the heredity at issue is the targets', who are not patients of the `create`.
- **tt21209692 The Good Fight.** `by_heredity` "to counter what it inherits" makes every treatment of an inherited disease a genetic act, the marrow transplant included. In the judgements, the acts of institutions *blocking* gene therapy were the main material (direction −1, condemned), which worked well.

## 2. Rules that were unclear or had to be interpreted

1. **`by_heredity` "to counter what it inherits" (`2_facts.md` §2.4)** is too wide. Any treatment of a hereditary disease (a marrow transplant, a donor backing out, an insurer refusing to pay) becomes a genetic act with technique `none`. §4 of `3_judgements.md` then gives non-genetic therapy direction 0. The two documents pull apart, and the thread inflates.
2. **The help declined (§2.3) loses the eugenic aim.** In *The Black Stork* the declined care is coded, but the descendants it is meant to prevent cannot be recorded. Either allow `prevented` patients on a declined `care` with `by_heredity: yes`, or code a second `prevent` sharing the order.
3. **Purpose, motive and success on a *declined* act.** Is the purpose that of the act declined (heal) or of the declining (shape_heredity)? `success: stopped` refers to the declined act, but purpose seems to refer to the decliner. I coded the decliner's purpose in *Black Stork* and the declined act's purpose (`heal`) in *Good Fight*, which is inconsistent. The rule should say which.
4. **`agency` for subconscious or conditioned acts.** The key has no place for a person acting without deliberation (sabotage driven by a breakdown, sleepwalking under a conditioning virus). `instinctive` forces motive `drive`; `nonvolitional` drops the purpose.
5. **`agency: not_stated`.** No rule says what purpose, motive, success, beneficiary and `defies` take when agency is `not_stated` (a vision, an unnamed thief, unnamed police). I used `not_stated` for each and `defies: none`.
6. **`modify` versus `damage` for engineered viruses that act on behaviour or the mind** (Code 46) and for killing by injected DNA (Forbidden World). Step 2 of the decision key ("genome changes") wins even when the story's point is death or control.
7. **`regime` for secret settings.** In Eureka (a secret town) and Forbidden World (a remote station hiding one fact), the test "secret → clandestine" fires on the setting's secrecy, not on the practice's legality.
8. **Minimum set and S9 for survivors.** S9 asks for "the action that ends its story", but survivors (Colby and Tracy, Forbidden World) have no ending action, so they get no fate.
9. **Direction for participants who are neither abstract nor makers** (heroes, regulators, victims). §4 asks for a direction on each judged element, but only actions, abstract participants and makers enter the tiers. I gave these participants 0 with "not a maker" as the reason. A blocking regulator (FDA) or a funder that holds research back (NIH) is arguably a negative "sponsor", and the rule does not say.
10. **The tier rule lets one act decide.** In *Rightful Heir* a single condemned concealment makes the work negative, while the cloning itself is `contested`. The derivation tends to be decided by side acts whenever the central genetic act is contested.

## 3. Vocabularies

- **Missing:** a purpose for environmental clean-up or remediation (Seeds of Destruction: plants made to absorb toxins; `protect` used). There is no `contested` value in `genetic_status` (Code 46: the sources disagree whether William is a clone). The `agency` key has no value for acts done without deliberation by a person (subconscious, conditioned). There is no act for "memory programming" or the implanting of an identity (`raise` used).
- **Hard to tell apart:** `reject` against `care` declined (a refused trial place, a refusal to fund); `prevent` against `damage` for conditioning; `affected` against `prevented` for an aborted fetus that already exists; `reveal` against `argue` for a warning ("leave the island"); `free` against an outcome of another act for an accidental release (the seed in Seeds of Destruction).
- **Never used in my works:** `substitute`, `transmit` with `intentional` agency, `relieve` (except in Black Stork), consent `proxy_deceived`, `decided_by` `will` and `chance`, the technique `swap`.

## 4. What the coding misses or records uselessly

- **Misses:** the difference between a genetic element as the *subject* of a work and as a *McGuffin* (Scorpion). `prominence` covers it only partly, and the portrayal counts the McGuffin's acts fully. The work's *world*: Code 46's regime is felt in every scene, but it enters only as one backstory `rule`. The religious frame that sanctifies an act (*Black Stork*: Jesus receiving the soul; *Rightful Heir*: faith over biology) has no place in the coding, although it carries the judgement.
- **Useless or near-useless here:** the full participant trait block for populations, things and organisations (dozens of `not_applicable`s). `known_at_start` on memberships. Separate `discover` and `reveal` actions for a test whose result is told in the same scene (Rightful Heir): they double the count with no gain.

## 5. Writing `central_conflict` first

It was easy and quick, one sentence per dossier. The coding did not make me want to change the sentences. For *The Third Twin* the sentence stresses the cover-up and the framed boyfriend, while the coding shows the nature/nurture test of the clones as the core idea. This is a difference of emphasis that the analysis may find interesting. For *Rightful Heir* the sentence (faith against a manufactured symbol) matches my analyst reading (neutral) better than the derived value (negative), which supports keeping the sentence apart.

## 6. Changes I would make, ranked

1. Narrow `by_heredity` "to counter": only acts aimed at the inheritance itself (selection, gene therapy, sterilisation, eugenic choices), not every treatment of an inherited disease.
2. Allow the eugenic aim of a declined treatment to be recorded (`prevented` patients on a declined `care`), and state whose purpose a declined act carries.
3. Give the portrayal a guard against side acts deciding: weight the central genetic act (the first `create`/`modify` or the act the work is built on) more, or let a `contested` central act make the result `mixed`.
4. Add an `agency` value (or a key rule) for persons acting without deliberation (subconscious, conditioned, sleepwalking).
5. Add `contested` to `genetic_status`, and a `remediate` purpose.
6. Make `regime` judge the legality of the practice, not the secrecy of the setting.
7. State the direction for blocking regulators and funders as participants.
8. Let a test and its telling in one scene be one action.

## 7. Time and effort

The fact coding took most of the work, mainly segmentation (choosing what to merge to stay near the length target) and the slots `by_heredity`, `agency` and `act` in borderline cases. The participant blocks were mechanical once I used defaults. The judgements were quicker. Directions took the most thought, especially for acts by non-geneticists on genetic products (trafficking, theft, regulation). Writing the doubts took about a fifth of the time, and they hold most of the useful information about the codebook.
