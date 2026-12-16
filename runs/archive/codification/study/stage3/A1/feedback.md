# Feedback, agent A1 (stage 3)

## 1. The works

- **Island Claws (tt0080933).** The dossier comes from one review and does not settle the cause: a nuclear spill (an accident) or "genetic tinkering" at the lab (deliberate). `agents: contested` can list both candidates, but `agency` takes one value, and the act's direction depends on which candidate is meant (+1 for tinkering, 0 for the spill). Prominence (subplot or mention) was a guess.
- **Rightful Heir (tt0708767).** The judgement analysis was hard. The derived value depends on how the compromise is read: keeping the clone as figurehead is either "using a made being as a means" (+1) or "an act on a made being as a person" (0), and with +1 the result lands exactly on the one-third threshold for `mixed`. The episode's thesis (faith and "the words" matter more than the man) cannot be an idea, because ideas are only heredity claims. I coded it as arguing against "blood makes Kahless".
- **The Third Twin (tt0130423).** The facts were easy. Two things were not: the Pentagon's role (client or instigator, and the dossier says it is unclear), and whether the first arrest was of Steve or of the rapist (the dossier is ambiguous). `borne_out` for the criminal-gene idea is honestly `mixed` ("aggression and lack of education"), so heredity_stance needed the made-being clause.
- **One Piece (tt0388629).** This took the most work: two arcs, 40 actions, 37 participants, a fan-wiki dossier, events cited only to the manga, and a Wano-arc event that belongs to neither arc. Sora's counter-drug is a drug, so not genetic under §2.4, yet it is genetic by_heredity because it counters a designed nature. The two arcs give opposite heredity stances, and no pooling rule exists for heredity_stance or identity_stance.
- **Never Let Me Go (tt1334260).** The facts are systemic and have no named maker or harvester ("society's medical system"), so a vague organisational agent carries the key acts. The donors' consent fits no value (see §3). Hailsham's closure has no agent and no reason.
- **Limitless "Badge! Gun!" (tt4981310).** Short and easy. The open questions were whether the general was hit (not stated) and whether the three dead men were tests or collateral. Lineage was the best fit for a patrilineal marker.
- **Hobbs & Shaw (tt6806448).** The facts were easy. For the judgement I applied the curator's ruling, which names this film. That ruling made the analysis non-blind: from the dossier alone I would have judged the creation `contested` ("can be used for good or evil").
- **Dual (tt9005184).** Sarah commissions the clone but does not make it, so it was unclear whether "the maker against its product" (§2.3) covers her demand to have it decommissioned. A client who orders a service for others' benefit sits awkwardly between instigator and beneficiary. Applying the "Dual" worked reading was easy because it is spelled out.

## 2. Rules unclear, contradictory or interpreted

1. **§3.1 / format, the argue topic.** Every `argue` needs exactly one knowledge, idea or practice as topic. Proposals about what to do with one being have none: Worf's compromise, Ruth urging Kathy and Tommy to seek a deferral, a clone's request to live. I forced a knowledge or practice topic, with doubts.
2. **§4, worked readings that collide.** "Using a made person as a means carries on the practice" (+1) and "acts on a made being for what it is as a person" (0) both fit installing the Kahless clone as Emperor. Here the choice flips the derived value (mixed, or negative). The `mixed` threshold "at least a third" is hit exactly by 2 against 1, which makes it fragile.
3. **§2.2, contested agent with different agencies.** There is no way to say "accident if A, deliberate if B" (Island Claws).
4. **§2.3, maker against its product.** It is unclear whether this covers a commissioner or owner who is not the maker (Dual) or the maker's heirs. I applied it.
5. **§2.4, drug against by_heredity.** A drug that counters an engineered nature is genetic only by reason, so its technique is `none`. This works, but it should be stated.
6. **Units.** The pooling rule covers portrayal only. heredity_stance and identity_stance across units are undefined (One Piece arcs: anti_determinist and hereditarian). Events between arcs (Wano) have no unit.
7. **§2.10 instigator.** A client who orders an act for others (Sarah for her family) is the instigator by the letter of the rule, but the rule reads as if clients are only beneficiaries.
8. **§2.6 patient listing.** An accusation that harms a group's standing (locals blaming Haitians) has no listing rule for an `affected` patient on an `argue`.
9. **§5, practice_at_end with no fate shown.** I used a list with `not_addressed`. The rule says to list only what the story shows, which suggests an empty list instead.
10. **Directions for exposure and reveals.** Whether exposing a secret programme points −1 depends on "what it is done for". In crime plots (Limitless, The Third Twin) the purpose is both to solve the crime and to end the programme, and I chose differently in the two works for close cases.

## 3. Vocabularies

- **Missing:** `origin` for built machines (Data: proposed `built`); `consent` for beings raised to accept their use (proposed `conditioned`); `defies` for acting against one's own programming or design (S-Snake: proposed `design`); `mental_state` for depression (proposed `depressed`, or widen `unstable`); a `purpose` for clearing someone or acquittal (I coded Steve's release as `punish`); a topic rule for `substitute`.
- **Never used:** transmit, prevent, halt (except one), `selection`, `swap`, `recombination`, `evolution`, `proxy_deceived`, `contested` foresight, `unresolved`.
- **Hard to tell apart:** `reform` against `protect` against `bond` for purposes of persuasion; `coerced` against `overridden` for forced surgery; `affiliation` for kings, outlaw labs and national institutes (`military`, `civil_government`, `independent`?); `use` against `damage` for a self-injection meant to hide a virus (Hobbs & Shaw); `discover` against `damage` for a duel that tests identity.

## 4. What the coding misses or records uselessly

- **Misses:** a work's thesis when it is not a heredity claim (faith over proof in Rightful Heir; "what is a soul" in Never Let Me Go). Ideas only take claims about heredity, so these theses fall out of the portrayal. Systemic complicity (a society that "looks away") has only a vague organisational agent. The double role of a scientist who is both maker and victim of an institution (Vegapunk) shows only in scientist_ethics. Whether a genetic element is a deliberate mystery (Island Claws) is not recorded.
- **Useless or noisy:** `technique` on reveals and conceals of genetic facts (always none or inference); `known_at_start` on routine memberships; `realism` for fantasy worlds; product outcomes such as `mind: none: intended`. Also the participant judgement's `tier` tag: I added it to make the derivation explicit, but the format does not ask for it, and it should be computed from roles.

## 5. central_conflict

Writing it first was easy for single films. For One Piece I wrote one sentence for the series and one per arc, which the format implies but does not say. The coding did not make me want to change any of them. Rightful Heir's sentence is about faith and power, not cloning, and the coding confirmed that the genetic element serves that conflict. Hobbs & Shaw's sentence has nothing genetic in it, which is itself informative.

## 6. Changes I would make, ranked

1. Let an `argue` about a course of action take a concrete participant (the being whose fate is urged) as topic.
2. Give a precedence order for the §4 worked readings when two fit one act (a made being used as a means, or acted on as a person), and say whether a value exactly at one third is `mixed`.
3. Define pooling for heredity_stance and identity_stance across units, and say where between-arc events go.
4. Allow agency per candidate when the agent is `contested`.
5. Add `built`, `conditioned`, defies `design`, and a depression value.
6. State that "maker against product" also covers a commissioner or owner, or say that it does not.
7. Keep curator rulings that name a specific work out of the coders' documents, or accept that those works are coded non-blind.

## 7. Time and effort

One Piece took about a third of the total. Next came the judgement directions, especially for acts that touch a product (Rightful Heir, Hobbs & Shaw). The participant boilerplate (about 25 slots each) is mechanical and was scripted. The doubts took real time but were the most useful part.
