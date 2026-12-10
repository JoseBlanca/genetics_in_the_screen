# Can scientist types be derived from the coding? (review of 1_foundations, 2_facts draft 5, 3_judgements; 2026-12-09)

Report of the scientist-types reviewer, saved by the main session (the agent could not write
files). Curator decisions on its proposals are at the end.

## Verdict

**Partly: as it stands the coding recovers about half the scientist types worth finding, mostly
the less famous half.**

- **Sharply, by rule:** the types defined by what the scientist does, to whom and for whom:
  self-experimenter, creator-parent, abandoning creator, saving a loved one, eugenicist,
  Cassandra (warns, ignored, proved right), expert explainer, diagnosing clinician, gatekeeper,
  scientist-as-subject (clone or carrier), faceless collective, institutional scientist.
- **Weakly or not at all:** Haynes's classic types that rest on portrayal (alchemist/mad,
  unfeeling, stupid virtuoso) or on a change of heart (repentant). They depend on the portrayal
  traits, `life_outside_work` and motive, which the dossiers (plot summaries) will mostly leave
  `not_stated`. Without them mad, Faustian, cold corporate and misguided idealist collapse into
  one cluster: maker, consent missing, harm follows.
- **Not recoverable:** types defined by hierarchy (assistant, female assistant, junior who defies
  the boss); the real historical person (Mengele); the procedural forensic scientist (anthology
  rule).
- **Unsupervised clustering will not return Haynes's types:** it will split scientists by plot
  function and setting, which are always filled. Types are better built as computed axes
  (function × setting × disposition), with clustering as a check.

## Types and the slots that identify them

R = rule; C = cluster only; — = not recoverable.

| # | Type | Identifying slots | Recovery | Separation |
|---|---|---|---|---|
| 1 | Alchemist / mad scientist (Haynes) | maker; purpose mastery/know; motive ambition/curiosity; obsessive; unstable; independent; consent missing; foreseen harms; product damages maker; earned harm | R/C | fuzzy: the "mad" traits are sparse; merges with 2, 4, 8 |
| 2 | Malevolent scientist | motive power/cruelty; purpose weapon/control; antagonist; condemned | R | sharp if motive stated |
| 3 | Stupid virtuoso (Haynes) | eccentric; unworldly; comic register; unforeseen harms | R | sharp but rare; register is per work |
| 4 | Unfeeling scientist (Haynes) | warmth cold; sacrificed/work_only; use/confine of people without consent; indifferent | R/C | fuzzy, sparse slot |
| 5 | Heroic adventurer (Haynes) | protagonist; care/halt/damage-to-product to protect; endorsed | R | moderate; heroics often off the thread |
| 6 | Helpless scientist (Haynes) | maker; product later used by an organisation; unforeseen harms; argue failed | R (sequence) | moderate; the maker's loss was invisible |
| 7 | Idealist (Haynes) | motive compassion/belief; heal; consent agreed/proxy; scrupulous | R | sharp if motive stated |
| 8 | Institutional scientist | affiliation; member_of; organisation instigator; motive duty/wealth | R | setting is an axis, not a type |
| 9 | Sponsor-visionary (Hammond, Leekie) | authority; instigator; wealth/belief/ambition | R | outside a makers-only population |
| 10 | Whistleblower / defector | member_of O, then reveal/free/halt/argue against O | R (sequence) | relations could not change |
| 11 | Repentant scientist | maker later halts/prevents/damages own product; ethics to conflicted | R | remorse without an act had no fact slot |
| 12 | Creator-parent | maker + rearing_parent_of/raise/accept or genetic_source_of | R | sharp; nurturing vs abusive |
| 13 | Abandoning creator | maker rejects product; product later damages maker | R | sharp |
| 14 | Saving a loved one | motive love; relative beneficiary; heal/replicate | R | sharp |
| 15 | Self-experimenter | agent = patient of modify/create, agreed | R | sharp |
| 16 | Eugenicist | shape_heredity; prevent/reject/rule by_heredity; argues group/mind ideas | R | sharp |
| 17 | Fictionalised real scientist | none | — | no flag |
| 18 | Forensic geneticist | scientist+investigator; discover{molecular_test; identity}; not a maker | R | lost to the anthology rule |
| 19 | Diagnosing clinician | clinician; discover/reveal disease; inform/heal | R | sharp |
| 20 | Gatekeeper (GATTACA) | discover{molecular_test} + reject/rule by_heredity | R | sharp |
| 21 | Cassandra (Malcolm) | argue against, failed, idea borne_out yes; not a maker | R | sharp |
| 22 | Expert explainer (Bruckner) | only reveal/argue, purpose inform | R | sharp; likely the commonest |
| 23 | Scientist as subject (Cosima) | own genetic_status ≠ none | R | sharp |
| 24 | Faceless collective | group + scientist + member_of | R | sharp |
| 25 | Coerced / captive scientist | used by an organisation, coerced | R | only if the coercion is coded |
| 26 | Amateur turned researcher | expertise lay → scientist; love | R | sharp |
| 27 | Female scientist types (Flicker) | sex × partner_of, life_outside_work, motive, rank | partial | rank not coded |
| 28 | The assistant (Igor, Montgomery) | none | — | no subordination relation |

## Test codings (8 works, 17 figures)

10 placed sharply, 4 only by setting or a single action, 3 not recoverable (Delphine the
defector, Montgomery the assistant, Mengele as a historical figure). None got its Haynes type from
the portrayal traits: Moreau and Brundle read as mad scientists because of what they do.
- *The Fly*: Brundle, self-experimenter (sharp); jealousy has no motive value.
- *Jurassic Park*: Wu institutional with no disposition; Hammond sponsor; Malcolm Cassandra;
  Grant and Sattler heroic, but cluster with the geneticists (no field slot).
- *GATTACA*: the geneticist has one action; Lamar, gatekeeper turned humane.
- *The Island of Dr. Moreau* (1996): alchemist + creator-parent; Montgomery lost.
- *Splice*: Elsa abusive creator-parent + subject; sex with Dren has no clear act.
- *Rise of the Planet of the Apes*: Will, saving a loved one + creator-parent + institutional.
- *The Boys from Brazil*: Mengele eugenicist/malevolent, historical status invisible; Bruckner
  explainer.
- *Orphan Black*: Cosima subject, Leekie sponsor, Duncan creator-parent, Delphine uncodable; the
  15-action cap starves the five scientists.

## Gaps and proposals, and the curator's decisions (2026-12-10)

| # | Proposal | Decision |
|---|---|---|
| G1 | Relations can change; relation `works_under`; S6 keeps named assistants as co-agents | applied (2_facts §3 S6, §4) |
| G2 | trait `attitude_to_own_work` (committed · doubting · regretful); split motive `duty` into `orders` and `obligation` | applied (§1.1, §2.9) |
| G2b | a dossier sentence on how each scientist is characterised | postponed; the coding test measures how sparse the portrayal traits are |
| G3 | anthology series code recurring characters; serials 15 actions per season | postponed |
| G4 | the population for the type analysis | in 4_analysis (to rewrite) |
| G5 | trait `real_person` | applied |
| G6 | key for mixed expertise | applied |
| G7 | loss of control: the previous holder is an affected patient | applied (§2.3) |
| G8 | per-character register | not adopted |
| G9 | sex between scientist and creation: accept if mutual, use if imposed | applied (§2.3) |
| G10 | types as cells of function × setting × disposition, clustering as check; fix 4_analysis mappings | noted in 4_analysis §2.4 for the rewrite |
