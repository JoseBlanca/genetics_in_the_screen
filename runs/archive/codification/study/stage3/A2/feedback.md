# Feedback, agent A2 (stage 3)

Works: tt0500236 *Children of Auron* (Blake's 7), tt0751137 "Home" (The X-Files), tt0660911 "Constant Craving" (NightMan), tt0275847 *Lilo & Stitch*, tt0374455 *Stargate Atlantis*, tt2234222 *Orphan Black*, tt6078822 *The Escape*, tt20562862 *Bigfoot vs Krampus*, tt8589698 *TMNT: Mutant Mayhem*.

## 1. Per work

- **Children of Auron.** Hard: whether Ginka's claim is a lie (`conceal`) or a true report (`reveal`). The dossier says "convinces her", and only "Servalan feels her children die" decides it. No motive fits "wants children of her own" (proposal `posterity`). The derivation gives negative because the villain's three acts aimed at getting the cloning point +1. I read the episode as mixed: Auron's cloning is admired and saved.
- **Home.** Easy to segment, hard to place on the genetic thread. Incest is natural reproduction, so every direction is 0 and the derived value is neutral, which I agree with. Open points: whether burying the deformed baby is a eugenic killing (+1, as in *The Black Stork*), and whether pain insensitivity is genetic (the dossier hedges). No sex/`accept` action could be coded with consent, because the dossier says only "a willing participant".
- **Constant Craving.** A vampire has a genome. `kind` changes from `supernatural` to `human` through a `modify`. Who drained Keith is not stated. The bite (a `use` with no stated purpose) and the transformation (`modify`) had to be split.
- **Lilo & Stitch.** 20 actions. The capture attempts were hard to give a direction: are they containment of a made threat (−1) or done for Jumba's release (0)? The purpose rule decides 0, but the two readings give opposite contributions. The rule that drops a refusal that is later reversed removed Jumba's refusal to rescue Lilo, which is the hinge of his redemption.
- **Stargate Atlantis.** The heaviest work: 47 actions, 3 arcs and 3 episodes. The dossier often has the passive voice ("is killed", "is forced back onto the retrovirus", "were turned human again"), so many agents are `not_stated`. Choosing the units was a judgement call (is Keller's therapy part of the retrovirus arc?). The pooled value is negative, which matches my reading.
- **Orphan Black.** 22 actions with 36 participants for a 5-season serial. Agent or executor was unclear for Helena (a "used" assassin) and Duko (ordered by Cho). The dossier has no inline source tags, so the labels ("eccentric") cannot fill portrayal traits. No purpose fits killing beings judged "abominations" (proposal `eliminate`).
- **The Escape.** A thin dossier. The derivation turns on one condemned act: delivering Lily as cargo, which I gave +1 as "using a made person as a means". That gives negative. I read the short film as neutral.
- **Bigfoot vs Krampus.** `minor` coding, 6 actions. Kali declining to re-clone was hard: is it renouncing (−1) or done for love (0)? The purpose question settles it at 0.
- **TMNT: Mutant Mayhem.** The ooze reaching the turtles in the sewer: C9 puts an accidental infection on the act where it happens, while S5 starts a new action when a non-volitional process reaches new patients. I followed S5. No technique term exists for reversing an alteration (the retro-mutagen).

## 2. Unclear or conflicting rules

1. **Accident outcome against a new action (§2.2 C9 against S5).** TMNT: the mutagen spilled in a killing reaches the turtles later, elsewhere. The two rules give different actions, and so different agents, genetic status and minimum sets.
2. **The direction of acts that capture or contain a made being (§4).** Three readings could apply: containing a threat from its making (−1), done for another end (0), and acts on a made being "for what it is" (0). In *Lilo & Stitch* (Jumba, Gantu) and *The Escape* (Holt) the choice flips the sign of a condemned act. The purpose question helps, but an agent often has a stated motive (early release, ambition) and an institutional purpose (contain) at once.
3. **The subordinate rule (§2.2) against named executors (§2.10, S6).** Helena (Prolethean assassin) and Duko (Cho's order) are named characters acting on orders. §2.2 says the executor is not coded, while `works_under` and S6 imply they are.
4. **Labels for portrayal traits (§1.1).** The rule needs an inline source tag. The qwen dossiers (*Orphan Black*) cite sources only in the header, so their labels never count, while the Wikipedia-tagged dossiers' labels do. The rule therefore depends on the dossier model, not on the work.
5. **`expression` with no prediction (§2.4).** Natural transmissions where the parents predicted nothing (*Home*) have no value; I used `not_stated`.
6. **The tier rule lets a villain's acquisition of a technology outweigh the work's admiration for it** (*Children of Auron*): three condemned +1 acts against one endorsed +1 act. The practice participant (endorsed) sits in a lower tier and never counts.
7. **Agentless species origin (§2.3 key).** A species arising by evolution (the Wraith from the Iratus bug) is neither `create` (by design) nor `transmit` (ordinary descent with a variant). I used `modify` with agent `none`.
8. **`substitute` is missing from the §2.4 genetic list.** Passing as one's genetic copy (Sarah as Beth) is not genetic by the list, although it turns on the shared genome.
9. **Units and `coding_basis`.** Units can be thin while the series is complete. There is no per-unit note.

## 3. Vocabularies

- **Missing:** motive `posterity` (to have one's own offspring or continuation: Servalan); purpose `eliminate` (removing beings judged not to belong: the Proletheans); technique `reversal` (retro-mutagen, retrovirus reversions); relation `maker_of` (Jumba and Stitch, Phillips and Lily: the maker bond the films turn on is recorded only through the `create`); a trait term for physiology such as feeding (the Wraith therapy: I used `behaviour`).
- **Never used:** `proxy_deceived`, `contested` agency, `prove`, `spare_parts`, `selection`, `swap`, `real_setting`, `imposed`, `gender`.
- **Hard to tell apart:** `use` or `confine` for transporting a purchased person (*The Escape*); `reject` or `free` for desertion or escape from a group; `care` or `free` for evacuating gene stock; `bond` as a purpose for making a "family" of mutants.

## 4. What the coding misses or over-records

- **Misses:**
  - Which side the work takes between a practice and the people who seize it. *Children of Auron* loves Auron's cloning and condemns Servalan, and the derivation cannot tell admiration of the science from its misuse.
  - The maker–product bond as a lasting relation: *Lilo & Stitch* and *The Escape* end on it.
  - Passive-voice dossiers leave agents `not_stated` on key acts (Michael's death, the Athosians' restoration), and those acts then point nowhere.
- **Over-records:**
  - For long series, the per-participant portrayal traits are almost all `not_stated`.
  - Long lists of `not_applicable` slots on non-genetic acts.
  - Fights, captures and rescues in action plots add many minimum-set judgements with direction 0. They are needed for fates, but they do not inform the portrayal.

## 5. central_conflict first

Easy, and it went quickly. For *Stargate Atlantis* I wrote one sentence per unit on first reading too, since units need their own. The coding did not make me want to change them. Two would read differently now: *Children of Auron*'s sentence stresses the tyrant and the plague, while the coding shows the episode's centre is the cloned children, including hers. In *Lilo & Stitch* the sentence "between the nature it was made with and the family" fits the coded idea that the film is built to test well.

## 6. Changes I would make, ranked

1. Give acts that capture, contain or recapture a made being one decision. Is the agent's own purpose containment of the made threat, or its own gain? Say which purpose wins when both are stated.
2. Settle C9 against S5 for accidents whose effects reach new patients later or elsewhere.
3. Let an endorsed practice weigh against the condemned acts of those who seize or misuse it, or record "misuse by others" as a direction-0 reading.
4. Allow header-level sources for portrayal labels, or state that labels only count with inline tags, and tell the dossier writers.
5. Add `posterity`, `eliminate`, `reversal`, and a `maker_of` relation.
6. Allow a per-unit `coding_basis`, and a unit for a long arc above which S8 is waived.
7. Make named executors under orders explicit: agent with `works_under`, and the orderer as instigator.

## 7. Time and effort

*Stargate Atlantis* took about a third of the whole effort: units, numbering across units, and the many passive-voice agents. *Orphan Black* came next (participants and relations). The judgement minimum set was fast once the facts were coded. The longest single decisions were the directions of capture and containment acts and of a villain seizing a technology. Writing the facts as compact helper scripts saved most of the JSON-writing effort.
