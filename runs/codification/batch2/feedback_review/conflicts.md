# Conflicts stage, batch 2: what the coders' feedback asks of the rules

This covers 87 `feedback.md` files: 29 batches, each with 2 coders and 1 adjudicator. The rules are sheet B, `docs/agent_docs/sheets/B/conflicts.md` (cited as §n). Codes used:
- **MV**: a wrong someone does.
- **MT**: a moral tension, where the work grants both sides.
- **NV**: a harm with no will behind it, such as a disease.
- **AC**: an account, meaning a claim about what a being is or what made it.

K1–K8 are the steps of the sheet's decision key (§2). The agent counts are approximate. `pending_problems.md` has no conflicts items, so almost everything here is new.

## 1. Summary

| # | Problem | Agents | Examples | Status |
|---|---|---|---|---|
| 1 | One entry or several (K7) | ~50 | Piranha tt0078087, Charité tt5337806, Speed Grapher tt0805960 | new |
| 2 | MV `outcome` values overlap | ~55 | Cordon tt3560430, Strange New Worlds tt12327578 | new |
| 3 | How much to cite; quotes that repeat the facts | 29 adj., ~20 coders | all | new |
| 4 | "Playing God in one line" (MV-received_order) | ~35 | The Rain tt6656238, Cagaster tt9288892 | new |
| 5 | AC-H1 threshold | ~35 | Piranha, Get Ed tt0756486, Charité | new |
| 6 | `claimed_good` | ~40 | Piranha, Cagaster | new |
| 7 | Who is a victim or a violator | ~45 | Cordon, Tekken tt0272880, Scared to Death tt0081457 | new |
| 8 | K5: does an ambivalent figure grant a side? | ~25 | First Born tt0096584, SNW (Una) | new |
| 9 | Made threat, makers never shown | ~18 | Soy leyenda tt0149027, Lexx tt0631314 | new |
| 10 | `centrality` of backstory and serials | ~22 | Extinction tt0432021, The Rain | new |
| 11 | AC-G1/G2 presence and poles | ~25 | The Fugitives tt0457239, Sherlock Holmes tt0218791 | new |
| 12 | Vices, `whose`, quarantine, self-sacrifice, B1/B3, `torn`, units | 3–30 each | see §2.12 | new |
| 13 | A made germ never called genetic | ~5 | Left Behind tt0443567 | decided (DS9 ruling, 2026-12-21) |
| 14 | Driver's check missing from the prompt | n/a | n/a | decided, applied |

## 2. New problems, by effect on the coding

**1. K7, splitting (this changes the number of entries).** K7 says both "one entry per kind of harm, even one only mentioned" and "a step stays inside the wrong it serves, unless it has scenes of its own". Coders split and merged the same patterns both ways: Piranha's quarantine, the kidnappings in Ten Zan, Ilie's captivity in Cagaster. In serials nearly every step has scenes of its own, so Speed Grapher got 16 entries. Three cases are not covered:
- deaths that result from an experiment (Charité);
- a killing that is itself the use (the executed doubles of Infinity Pool, tt10365998);
- two violators with different aims (Santos and Sarr in Jurassic World: Chaos Theory, tt29899148).

§3's "a misdeed in one line is not a violation" also clashes with K7's "only mentioned".

*Recommendation (K7, curator's call):* ordered questions.
1. Is the harm a step? It stays inside the wrong it serves, unless it is a killing or other grave harm the work shows, or it has its own outcome (an escape, a rescue). Scenes alone are not enough.
2. Deaths that result from a use get their own MV-welfare entry. A killing that is the use stays MV-dignity alone. The coders already converge on this.
3. Different violators with different aims get separate entries.
4. A harm "only mentioned" counts only beside a wrong already coded in this work, and it must pass the genetic thread and K6 on its own. Add "except as K7 allows" to §3's MV row.

**2. MV `outcome` (an analysed field).**
- `prevails` includes "also impunity", which overlaps `unpunished`, and §6.2 sends all impunity to `prevails`.
- Cases not covered: exposure that costs the violator nothing (Cordon), a villain who succeeds and dies by his own design (Speed Grapher), a rule that stands while one victim goes free (Una), and a fate the sources stop before telling (tt1321713).

*Recommendation (§7, §6.2):* answer in order.
1. Regret about this wrong → `redeemed`.
2. Stopped, punished, exposed at a cost the work shows, or killed by one's own creation → `defeated`.
3. The intended harm done and nobody pays → `prevails`, including a violator who dies by his own design afterwards.
4. The harm stands but was not intended or was only partly done → `unpunished`.

Also: delete "also impunity", and judge a standing rule as a rule. Adding a sentinel `not_told` for a fate the sources don't tell (as distinct from `no_ending`) is a rubric change, so it is the curator's call.

**3. Citations.** In most batches, 30–50% of the adjudication records are about one or two ids in `acts`, `evidence.actions` or `cites`. Those are the action numbers, relations and ideas of the fact coding that an entry lists. The differences are not harmless: `derive_common.entry_cites` reads `acts`, the poles and `cites` to link entries to participants and ideas.

*Recommendation (§7 `acts`, §8, format):*
- `acts` holds the harming acts, including those whose `instigator` is a violator. A speech announcing a wrong goes in `evidence` unless it is the threat. Each act on a pole has a bearer of that pole as agent.
- `evidence.actions` holds those acts, plus the actions that show the harm and settle the outcome.
- `cites` holds the relation the wrong or pole rests on, and the ideas that are topics of the cited acts.
- Search `evidence_extra` before quoting.
- In `conflicts_adjudicator.md`, merge citation differences without a record.

**4. Playing God in one line.** It is unclear which lines count: "We desecrated human eggs", "ethically wrong", "almost like Frankenstein", "You're entirely my creation", "divine gift", or an episode guide's "evil plans". It is also unclear whether a broken ban alone counts (Blake's 7 tt0500271).

*Recommendation (§6.2):* a row of examples.
- Counts: a line that calls the making itself wrong (unnatural, a desecration, the maker as God).
- Does not count: danger or illegality only (a broken ban → MV-security), praise, a claim of ownership, a charge of hypocrisy.
- "Framing" means only the work's own voice: narration, a title card, the closing moral.

**5. AC-H1 (feeds `what_makes_us`).** "Heredity simply asserted → an entry" gives an AC-H1 to every engineered monster ("a matter of genetics", Piranha) and every inherited power (Get Ed, Guardians 2 tt3896198). There are three related questions:
- A condemned, unmocked villain's eugenics was coded `nature` in Yor (tt0084935) and `open` in tt0592582.
- Claims of hereditary worth ("life unworthy of life", Charité, tt22881862) force a made-up `will` on pole 2.
- A transformation nobody comments on (Lexx) is unclear.

*Recommendation (§3, curator's call):*
- An entry needs someone to voice a claim about what made a being the work treats as someone. A remarked-on plot test also counts. How a monster or power was made is the premise, not an account.
- Insults do not contest a heredity claim, so the villain's claim stays `nature`. Confirm this, because `nature` will then be frequent.
- Allow pole 2 `not_stated` alongside `borne_out: not_nature`.
- Decide whether claims of worth are AC-H1.

**6. `claimed_good`.** There is one value for two violators (Piranha: knowledge and security) or two motives (Khan: revenge and his crew). Cover-ups, thrill and escaping exposure are not covered, and `none` blurs with `not_stated`.

*Recommendation (§7):* the good the violator names for this act; else the facts' motive; else a dossier line. A cover-up takes the claimed good of the wrong it protects. Escaping punishment → `welfare`. Pleasure in harm → `none`. With several violators, take the leader's good and put the others in `doubts`.

**7. Victims and violators (feeds the practitioner roles).**

*Recommendation (§7):*
- **Victims:** the patients of the cited acts who are shown harmed, people put in danger in a scene, relatives whose grief is shown, and a wrongdoer hurt by his own creation. Not those who only oppose the wrong. A member of a listed group only when harmed in particular. A population that is not a participant → `[]` with a doubt.
- **Violators:** include a superior who orders, funds or knowingly lets the wrong run, and one who obeys while objecting without coercion (`torn: yes`). Exclude backers who are only suspected and preachers who ask for no act. Made henchmen count unless the work shows their will taken.

**8. K5, granting (decides tension against violation).** Coders doubted four cases: a maker the ending punishes (First Born), a respected eugenicist (tt1622894), Mohiam in Dune (tt0087182), and Una's sincere defender.

*Recommendation (K5):* "Granted is not endorsed. A sincere defence in a scene by someone the work does not condemn grants the side, and `answer` records the rejection. A deceived supporter grants nothing. A protagonist who does what he feared and whom the story turns against → MV, `torn: yes`."

**9. Made threat, unseen makers.** K6 needs a shown violator, so coders used NV `source: unknown`. That loses the fact that people made the threat, which is the distinction the curator required for `origin`. Accidents with no one blamed get no entry: District 9 (tt1136608), The Fly II (tt0097368).

*Recommendation (§6.2, format):* add NV `source: made`.

**10. Centrality (§7).** Apply the `central` test first. A backstory making that a later scene takes up is central. A premise whose climax and resolution belong to another conflict is secondary. In a serial, judge against the final climax; one episode's climax does not make an entry central to an arc.

**11. AC-G1/G2 (appendix WK/AC).**
- AC-G1 needs someone who doubts, denies or defends the being's personhood. Using clones is MV-dignity.
- A copy with the memories declared "not him" → AC-G2 `pole_1`.
- When both `made` and `lost` are argued, code two entries.
- Being deceived does not make a bearer.

**12. One line each:**
- **Vices (§4).** Any vice may go with any good. `cruelty` when the suffering is the aim (revenge, extermination); `ruthlessness` when the victims are a means. Define `lying`/`deceit` and `exploitation`/`objectification`.
- **`whose`.** MT-D2 is `own` on both poles. In MT-C1 the agent is the user. Add a value `friend`.
- **Quarantine (Cordon).** §6.2 says MT-D1 while §6.3 says MT-B3; point §6.2 to the §6.3 institution row.
- **Self-sacrifice (appendix MT).** Code it only when hesitation, argument or mourning is shown (Alien: Romulus tt18412256).
- **M7.** When "the one" is the agent's own → MT-B1 (A Discovery of Witches tt2177461).
- **`torn`.** Hesitation before or during the act; regret afterwards is `redeemed`. One who switches sides bears both poles.
- **Units.** A later unit's action that settles an outcome may be cited in `evidence` (Jurassic World).

## 3. Settled by the rules already

- Knowledge from other films in a series: §0 limits the evidence to this work's files.
- A made creature with a will as violator: §7 "whoever the work holds responsible".
- Mockery against `borne_out`: §1 says it follows the story world.
- No value fits: the closest value plus a doubt (§8).
- A wrongdoer killed by his own creation is a victim: §7 already says so, though both analysts missed it in Blade II.

## 4. Operational notes

- **Missing acts.** The fact coding lacks acts in nearly every work: opposing arguments, orders to kill, captivities, cover-ups, and killings with agent `not_stated`. Add these to the facts prompt.
- **Timings.** Most agents coded five works in one pass, some by script (b04-c2), so per-work minutes are unusable.
- **Inflated records.** One split decision yields up to 4 adjudication records (b21).
