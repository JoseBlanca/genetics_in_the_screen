# Feedback from coder A2 (judgements, round 1)

13 works coded. Rule numbers refer to `sheets/A/judgements.md` unless I name another file.

## Where the sheet was unclear or forced a choice

1. **§9, purpose against effect for institutional barriers** (*The Good Fight*). The NIH underfunding sickle cell research (2), the FDA refusing to pay (9) and the NIH appeal (12) are done for other ends (racism, cost). So "point by their purpose" gives `0`. But their whole weight in the story is that they keep a gene therapy from a dying child. I coded `-1` by effect and wrote a doubt. With `0`, the derived positive portrayal rests on the heroes' arguments alone. The table needs a row for "an obstacle to a genetic therapy that is not aimed at genetics".

2. **§9, two purposes pointing opposite ways** (*Hawaii Five-O*). Kline deploys his own bioweapon (4, 11, 12) with purposes `weapon` and `reform`, the reform being to shock the world out of germ warfare. The sheet says "say which", but it gives no tie-breaker for an act of the practice done to end the practice. I chose `+1` (the act deploys the pathogen).

3. **§9, the forensics row and works about forensic genetics** (*Code of a Killer*). The work celebrates the invention and first use of DNA fingerprinting. Under "a test used only to identify → 0", the manhunt (4), Baker's push for it (3), Baker himself and the practice (PD) all point `0`. Only the discovery (2) and the method (KF) carry the portrayal. That is probably the intended result, but a line saying so, or an exception for works whose subject is the forensic technique, would help.

4. **§9 and §10, who is a practitioner.** Directions go to "practitioners", meaning agents of a genetic action (D §2.4). We do not see D §2.4, and the fact codings mark many non-genetic acts `by_heredity: yes`: refusals to treat (FDA and NIH in *The Good Fight*), the Hailsham upbringing and Madame's Gallery (*Never Let Me Go*), Poppy's mate choice (*Dobie Gillis*), the Peacocks' incest (*X-Files* "Home"). I could not tell whether these make their agents practitioners. I gave numeric directions to be safe. The sheet should either list the act types that count or tell the coder to give a direction whenever the agent has any `by_heredity` or genetic-technique act.

5. **Natural reproduction as a practice** (*X-Files* "Home"). §9 covers kinship acts (`0`) and eugenics without technology (`+1`). It does not cover deliberate inbreeding "to continue her lineage", or burying a deformed newborn because of its defects (act 2, `by_heredity: yes`). Is that burial a cull, meaning selection by heredity (`+1`)? I gave everything `0`, so the derived portrayal is neutral.

6. **§5, override thresholds.**
   - *Okja*: Mija, the protagonist the whole film backs, is carried `contested` only because she bears pole 1 of a secondary MT-C1 answered `open`. I overrode her to `endorsed`. None of the four override rows covers a protagonist whose judgement rests on much more than the one tension that carries to her.
   - *Okja*: the ALF's public exposure (11) and the knowledge it reveals (KT) are carried `contested` by the same tension, though the work presents the exposure itself as a good. I confirmed them. "Clearly departs" needs an example of an act that is good in itself but sits on a pole whose cost is disputed.

7. **§4 together with §6.3, a redeemed violator who is a maker** (*Hawaii Five-O*, Kline). §4 says to judge from the facts, "usually as a change". §6.3 says a practitioner whose work brought the harm is never `endorsed`. So I coded `condemned`, changing to `contested` after his sacrifice. Please state this combination explicitly. Also, the format allows no `entries` on a `judged` element except a clash, but the MV entry is the natural evidence for a redeemed violator (Kline; K in *Okja*). Allow the entry to be named.

8. **§8, the meaning of `after`.** "The order of the last action before it" is ambiguous when the change is caused by an act, such as a confession (Ruth, *Never Let Me Go*, act 9) or a sacrifice (Kline, act 14). Is `after` that act's order or the one before it? The fact codings' relation changes use the causing act (`ends after 6 because_of [6]`), so I followed that. Please say so in the sheet.

9. **C6 mockery against an AC entry borne out `open`** (*Dobie Gillis*). The dossier says the episode "never settles the question", and AC-H1 is `open`. But the believer, Poppy, is mocked. I judged the idea `condemned` by mockery and Poppy's rejections `condemned`. Which cue wins should be stated.

10. **`contested` against `unmarked`** for tragic protagonists and ironic acts. In *La Bête humaine*, Lantier is pitied as the victim of his blood and shown as a killer; I chose `contested`. In *Okja*, Nancy's sale of Okja's life is a welcome release with a mocked motive (16); I chose `unmarked`. §6.1's test ("both sides clearly shown") fits a staged debate better than a tragedy or an irony.

11. **Units** (*Stargate SG-1*).
    - The fact coding has no top-level `units` list. I rebuilt it from the actions' `unit` labels and the fact coder's doubt, which names arcs and episodes.
    - Participants carry no unit, so "a participant in two units is judged in each" (E2) has to be inferred from the actions.
    - In thin units (Harcesis, Prototype, Insiders) the only clear judgement is often of a villain known from the series' framing (the System Lords, Anubis, Ba'al). Their `+1` as makers or holders of a breeding ban then decides the unit through tier 3. Should a thin unit's antagonist be judged from series-level framing or left `unmarked`?

12. **§10, aims.** Multi-class aims are triggered by incidental purpose codes. In *Okja*, act 7's `reproduce` puts the meat company in the `personal` class. In *Annihilation*, the expedition (6) has `know`, `heal`, `love` and `curiosity`, so five non-central scientists need aims. Only central practitioners are used (D9), so limit the `aims` block to them.

13. **§10, scientists whose expertise changes.** In *Never Let Me Go*, Kathy becomes a carer (expertise `clinician` after act 8). I listed her with `weighs_people_first: yes`. The sheet does not say whether a mid-story expertise counts.

14. **E2b, `intervention_outcome` when the only genetic actions are natural or alien**, or the intervention never happens.
    - Natural transmission: *La Bête humaine*, *X-Files* "Home". Alien change: *Annihilation*.
    - Gene therapy never given: *The Good Fight*.
    - It is unclear whether a hereditary disease's harm counts as an outcome of "the genetic actions". I counted it, which gives `negative` or `mixed` where my reading is neutral or positive.

15. **§7, fates of a violator who escapes** (*X-Files* "Home", Mrs. Peacock and the eldest son). An escape is not a reward or a punishment, so `fate_earned` is unclear. The guidance covers only `fate_just` ("prevails → the escape undeserved"). I wrote `unmarked`.

16. **§6.2, when to judge relations.** "The relations the plot turns on" is all the guidance there is. I judged one or two per work (the bond in *Okja*, the incest in "Home", the brothers in *The Marching Band*). Another coder could easily judge none, which will show up as disagreement on optional elements.

17. **§6.2, the minimum set depends on the fact coding's outcomes.** Okja's attack on Mija (9) has no harm outcome in the facts, so it falls outside the minimum set although it is a protagonist's harmful act. Meanwhile comic acts with coded harms (Dobie's lie, 4; the botched deliveries, 8) fall inside.

## Works where everything points 0

*Annihilation* (alien change), *X-Files* "Home" (incest), *La Bête humaine* (inherited mania) and largely *The Marching Band* derive `neutral`. That matches my reading for three of them. It is worth checking that the curator wants alien and natural hereditary horror to be neutral.

## Length and use

- The core sheet (about 250 lines), the format and the appendix took about 30 minutes to read.
- The key (§2) and the carry-over table (§4) were quick to apply. §9 (directions) and appendix §A were consulted on every work and are where nearly all my doubts arose.
- The appendix §A table repeats much of the §9 table. One merged table, with the examples kept, would be shorter and avoid reading both.
- Per work: 10–20 minutes for short episodes, about 40 for *Okja* and *Never Let Me Go*, and much longer for *Stargate SG-1* (9 units, 60 judgements).
- The sheet's length felt right. What costs time is reconciling the purpose and effect readings in §9, not the amount of text.
