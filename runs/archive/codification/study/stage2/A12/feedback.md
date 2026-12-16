# Feedback, agent A12 (stage 2)

## 1. Per work

- **tt0052765 Picnic on the Grass (1959).** The central genetic act, artificial insemination, is only advocated and never done. The test on Nénette had to be coded as a `create` with success `stopped`, but nobody declines it: natural conception just overtakes it. Gaspard's magic wind, which drives the plot, fits no template, so I left it out. For the idea "science should replace passion", `borne_out: no` has no `decided_by` value: what decides it is nature or passion.
- **tt0500236 Blake's 7, "Children of Auron".** The villain is the instigator and the genetic source but not the maker, and her motive ("you simply want to reproduce") has no slot: instigators carry no motive, and no listed motive is "wanting children of one's own". Whether Ginka's claim is a lie (`conceal`) or the truth (`reveal`) is only inferred. The derivation gives `mixed` and I read `positive`: the villain's abuse of a sympathetic science counts against genetics.
- **tt0098107 Looking for Eternity.** The guardian refused and was then deceived, and no consent value fits that (proposal `proxy_refused`). Hélène's inquiry, the film's frame, has no findings in the dossier. The loss-of-control rule worked well for the "washed up" scientist.
- **tt0751137 X-Files "Home".** This is natural inbreeding, so every direction is 0 and the derived value is neutral, which I think is right. It was hard to decide whether incest done to continue the line is `by_heredity`, whether S10 parents "knew the risk" (they bury their deformed babies), and whether the family's breeding is a `practice`, which I needed for `practice_at_end`.
- **tt0161081 What Lies Beneath.** The work is a mention, so S11 leaves zero actions. The fact that the geneticist is a murderer is lost from the facts and survives only in participant traits and judgements outside the minimum set.
- **tt0370032 Ultraviolet.** I coded 22 actions, well over S8, because the protected acts alone come to about 12. The dossier gives two versions of the backstory. Two cases were hard. For a tear that infects the child, the rule says the agent is the pathogen and not the host. For the rebels who try to kill the weapon-child, the worked reading would give a direction that, once the act is condemned, counts in favour of genetics.
- **tt1334260 Never Let Me Go.** Whether Hailsham's upbringing and Madame's Gallery are `raise` or `discover` (testing "souls"), and whether they are genetic, was hard. The "maker refuses the product's request" rule does not fit, because Hailsham can grant nothing. `access` cannot say "imposed on one group for another's benefit".
- **tt4981310 Limitless "Badge! Gun!".** Easy to segment. Under the worked readings each investigative step (discover, reveal, arrest) is −1 and endorsed, so a procedural piles up negative weight from its genre alone.
- **tt20562862 Bigfoot vs Krampus.** The dossier is thin. Kali declines to re-clone her lover out of love, and with direction −1 that makes the derived value "negative". I read the work as neutral.

## 2. Rules that were unclear or had to be interpreted

- **Directions for acts by others on made beings, and for investigation (§4 of 3_judgements).** "Others ending a threat that comes from its making → −1" sits badly with condemned attempts on a made child (Ultraviolet action 9), where condemning the act turns into support for genetics. "Exposing a secret programme → −1" makes any endorsed police step count against genetics, as in Limitless. In both cases I set 0 or flagged the case.
- **Instigator or sponsor as "maker"** (§4, "acts on a product by who does them"). Servalan commissions and sources the clones but does not make them. When she destroys them over their parentage, it is unclear whether that is a maker's cruelty (+1), a by_heredity rejection of kin (0), or a renunciation (−1).
- **A declined act with no decliner** (§2.3). Is an intervention that is simply superseded (Picnic) a declined act, or a plan never carried out?
- **S11 and C16** leave a mention work with nothing to judge, even when its one geneticist is the villain (What Lies Beneath).
- **S10 "knew of the risk".** Must it be stated, or may it be shown (Home)?
- **The `by_heredity` boundary.** The rule does not say whether breeding within the family to keep the line going counts as "because of what the patient inherits", nor whether a regime harvesting clones counts.
- **`practice` participants.** Only "something done to it as a whole, or a regime". `practice_at_end` needs one whenever the story's genetic practice survives or ends (Home, Picnic).
- **Agent of a contagion carried by a protagonist** (Ultraviolet, the tear). The rule names the pathogen, but the story frames the act as hers.
- **Sentinels in `foresight`.** The list has no `not_stated`. I used it where the dossier is silent (Ultraviolet, Limitless).

## 3. Vocabularies

- **Missing:**
  - `decided_by: nature` (Picnic);
  - consent `proxy_refused` (Looking for Eternity);
  - affiliation `insurgent` or resistance (Ultraviolet, Blake's 7);
  - time `alternate_history` (Never Let Me Go);
  - a motive for wanting one's own offspring (Servalan; closest: love or pleasure);
  - an `access` value for "imposed on one group for another's benefit" (Never Let Me Go);
  - a relation for non-parental kin (cousins in Picnic).
- **Hard to tell apart:**
  - `confine` vs `use` for restraining someone to return them to a role (Picnic);
  - `affected` vs `source` for a woman to be inseminated;
  - `reject` by a third party who breaks someone else's bond (Picnic, action 4).
- **Never used in my nine works:** `substitute`, `prevent`, `rule`, `recombination`, `selection`, `swap`, `gender`.

## 4. What the coding misses or over-records

- **It misses** the scientist's role when the science is incidental (What Lies Beneath), and the fact that an abuser of a good science differs from a bad science (Children of Auron, Looking for Eternity). The tier rule cannot tell a villain misusing sympathetic cloning from cloning shown as evil, and `analyst_reading` is the only place where that difference survives.
- **It over-records** investigative and procedural steps, which carry directions only because they "expose". In action films it also records many non-genetic fight beats under S1(e) and S9.
- `realism` and `register` were often guesses from thin dossiers.

## 5. central_conflict first

It was easy, and the rest of the coding did not make me want to change any sentence. The sentence for Picnic is about passion against rational control of reproduction, which the coding later had to squeeze into a `natural_order` idea. That shows the sentence catching something the vocabulary misses, which is what it is for.

## 6. Changes I would make, ranked

1. In §4, keep acts that a story condemns because they harm a person (an attempt on a made child, routine police work) out of the portrayal. Give them direction 0 unless the act's aim concerns the practice itself. Otherwise genre and sympathy leak into `science_valence`.
2. Let an instigator or sponsor who commissions a product count as its maker for the "acts on a product" readings, and say which direction applies when the destruction is not to end a threat.
3. Separate "a villain abuses the science" from "the science is condemned". For example, a flag on the condemned act when the work endorses the practice elsewhere, or a tier-1 weighting by the practice's own judgement.
4. Adjust S11 so that a mention work records the acts of its genetics professional that end someone's story, so that the corpus keeps its geneticist-villains for objective 3.
5. Add the missing terms in §3, especially `proxy_refused` and `decided_by: nature`.
6. Allow `not_stated` in `foresight`, and say whether S10 knowledge of risk may be shown rather than stated.
7. Let a `practice` participant be coded whenever `practice_at_end` needs one.

## 7. Time and effort

The fact coding took about two thirds of the effort, most of it on deciding consent, direction and role in edge cases and writing the doubts. Segmenting Ultraviolet took longest. The judgements were quicker. Checking the derivation by hand against the tier rule was mechanical; I wrote a small checker for it in my scratch folder.
