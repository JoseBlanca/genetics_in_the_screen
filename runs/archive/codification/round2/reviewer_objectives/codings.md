# Test codings (reviewer_objectives), draft 4 codebook, from the dossiers only

Notation as in `2_facts.md` §7. `[!Pn]` marks a coding difficulty, discussed in `review.md` under problem Pn.
Works: Mimic (tt0119675), Hanna (tt0993842), Trading Places (tt0086465), Decoding Annie Parker (tt1464191).
Existing site `overall_portrayal`: negative, negative, not_evaluated, positive.

---

## Mimic (1997), tt0119675

Participants: ST Susan Tyler (human, single, adult, female/woman, scientist, affiliation not_stated; portrayal traits all
not_stated); PM Peter Mann (clinician+authority, civil_government, member_of CDC); CDC (organisation); WG Walter Gates
(scientist, not_stated); SD Strickler's pathogen (microbe, population); CR cockroaches (animal, population); CH children of
New York (human, population, child); JB Judas breed (animal, population, hybrid yes, sentient; origin from action 2); MJ the
fertile male (animal, single, member_of JB); VI victims (priest, Ricky and Alex, Josh, Manny; human, group); LN Leonard
(lay); CU Chuy (child); KN "the breed has survived and evolved" (knowledge).

1. SD damage → CH(affected; life:harm) | agency nonvolitional
2. ST create{engineering; ability [!P8: also fertility, lifespan, but trait is single]} → JB(product; reproduction:harm:intended (sterile), body:harm:intended (short lifespan)) | heal | not_stated [!P12] | achieved | instigator PM | caused_by 1
3. ST prevent{engineering; fertility} → JB(affected, incapable/no_one) | protect [!P11: no purpose for biocontainment; JP example uses `control`, which is power over people] | not_stated | failed | caused_by 2
4. ST free [!P11: no act for deliberate release into the environment; `free` is "ends confinement"] → JB(affected), CR(affected; life:harm:intended), CH(affected; life:benefit:intended) | heal | achieved | caused_by 2. Consent of the city: not codable (`free` is outside the consent rule) [!P11]
5. (agent none) modify{spontaneous [!P8: accelerated evolution by selection; no technique for natural selection]; fertility, appearance} → JB(affected; body, reproduction, genome) | caused_by 2 (the designed metabolism)
6. WG discover{inference; whole_genome} → KN(topic), JB(source) | know | duty | achieved | caused_by 5. (ST's tests: merged by S3? different agent, kept apart if room.)
7. JB damage → VI(affected; life:harm), confine → ST, CU(liberty:harm) | agency instinctive | caused_by 5. No foresight possible [!P3]
8. ST argue → PM, LN(addressee) | protect: kill the male | not_stated | achieved
9. LN care → ST, PM, CU (rescue by diversion), LN(affected; life:harm:foreseen) | protect | not_stated | achieved
10. PM damage{—} → JB(affected; life:harm:intended) | protect | duty | achieved | caused_by 8
11. ST damage → MJ(affected; life:harm:intended) | protect | not_stated | achieved | caused_by 8
End states: ST, PM, CU survive; no action ends their story [!P5].

## Hanna (2011), tt0993842

Participants: CIA (organisation, military or civil_government? [!P19]); EH Erik (human, single, expertise: none fits an operative
[!P19], affiliation CIA then independent, warmth warm); MW Marissa (authority, member_of CIA); MO the recruited pregnant women
(human, group; JZ Johanna among them, single); UN their unborn children (human, population, unborn); HA Hanna (member of UN;
child, female/girl, person, genetic_status trait_variant, variant_origin induced); IS Isaacs (lay?, hired by MW); KP Knepfler;
GM grandmother; FAM British family (group); TE technicians (group, scientist? not stated); KS the truth about Hanna's origin
(knowledge); ID1 "engineered temperament (no pity) decides what she is" (idea built to test) [!P4].
Relations: EH rearing_parent_of HA (secret_to_one, revealed_late yes); JZ genetic_parent_of HA (known).

1. EH use → MO(source, consent not_stated [!P10]) — recruitment; merged into 2 by S4? it has its own agent, kept | weapon | duty | achieved | instigator CIA
2. agent not_stated [!P13] modify{engineering; ability [!P8: also behaviour (no fear, no pity), intelligence]} → UN(affected, incapable/proxy? not_stated; body:benefit:intended (strength), mind:?:intended (no fear, pity) [!P15: is designed fearlessness harm or benefit "from the patient's side"?]) | weapon | — | achieved | instigator CIA | germline or somatic: not codable [!P8]
3. MW damage{by_heredity yes} → MO, UN(affected; life:harm:intended) | evade (hide the programme) | duty | partly (HA survives) | instigator CIA; MW halt → programme (merged, same purpose)
4. EH free → HA, JZ(affected; liberty:benefit) | protect | love | partly (JZ killed by MW: in 3)
5. EH conceal → HA(addressee; mind:harm:intended), KS(topic) | protect | love | achieved
6. EH raise → HA(affected) — isolation, assassin training | punish (kill MW) + protect | redress, love | achieved. by_heredity: not stated [!P4]
7. CIA confine → HA(affected, capable/... consent only coded on confine: overridden; liberty:harm:intended) | control | duty | achieved
8. TE discover{molecular_test; ability} → HA(source, overridden) | identify | duty | failed (sample dismissed as falsified)
9. HA damage → decoy, guards(life:harm:intended) | evade | self_preservation | achieved | caused_by 7
10. HA discover{inference} → KS(topic) | identify | not_stated | achieved
11. FAM accept → HA(bonds:benefit) — the nurture evidence of the film's thesis; excluded by S1 [!P4]
12. IS damage → GM, KP(life:harm:intended) | identify (locate HA) | cruelty | instigator MW
13. EH reveal → HA(addressee; mind:?), KS(topic) | revealed_late yes
14. MW damage → EH(life:harm:intended) | evade | duty | achieved; EH damage → IS (same scene, other agent)
15. HA damage → MW(life:harm:intended) | punish | redress | achieved
End state: HA alive, free, unharmed: no action ends her story [!P5]. 15 actions > S8 cap of 12 [!P16].

## Trading Places (1983), tt0086465

Participants: RD Randolph, MD Mortimer (human, single, authority, corporation, member_of DD); DD Duke & Duke (organisation);
LW Winthorpe (lay? he is managing director: authority; corporation); BV Valentine (lay, independent; the dossier stresses
"poor black street hustler"); CB Beeks (executes for the Dukes: not coded as agent, S2.2); OP Ophelia; CO Coleman; ID1 "some
people are inherently capable of success" (Mortimer); ID2 "environment decides success" (Randolph).

1. MD argue → RD(addressee), ID1(topic) | know | belief | — ; RD argue → MD, ID2(topic) (wager)
2. RD, MD use{technique: none fits [!P8]; ability} by_heredity yes → LW(affected, unaware; wealth:harm:intended, standing:harm:intended, bonds:harm:intended), BV(affected, unaware; wealth:benefit:intended, standing:benefit:intended) | know | belief? pleasure? (the "greedy" is a critic's word) [!P12] | achieved | instigator none. Experiment's finding (Valentine succeeds, Randolph wins): no slot [!P4]
3. LW damage → LW(affected; body:harm) (overdose; failed killing has no life outcome) | relieve | not_stated | failed | caused_by 2 [!P3: the experiment's gravest harm is recorded as LW's own act]
4. BV discover (overhears) → KN(topic) ; BV reveal → LW(addressee; mind:benefit), KN | caused_by 2
5. LW, BV conceal (forged crop report) → RD, MD(addressee; wealth:harm:intended; RD body:harm:unforeseen) | punish | redress, wealth | achieved | caused_by 4
End states: LW, BV, OP, CO rich (outcome of 5? no: their wealth is a benefit to the agents, not patients) [!P5]; Dukes ruined.

## Decoding Annie Parker (2013), tt1464191

Evidence problem [!P9]: half the "facts" about Annie (BRCA test, positive result, relief, ovarian cancer) come from the real
Annie Parker's blog (web_3), not from the film.

Participants: GM mother (human, single, disease_variant, inherited); AP Annie, JO Joan (idem); MCK Mary-Claire King (scientist,
academia, woman; fixation obsessive? "personal crusade"); PEERS her peers (group, academia); FAMS high-incidence families
(population); DIS families of the disappeared (population); KN1 BRCA1 location on chromosome 17 (knowledge); ID1 "some breast
cancer is hereditary" (idea).

1. (not_stated) transmit{natural_reproduction; disease} → GM(product; body:harm, life:harm) | nonvolitional
2. GM, father transmit{natural_reproduction; disease} → AP(product; body:harm ×3 cancers), JO(product; body:harm, life:harm) | nonvolitional [!P8: predisposition, not certainty; no slot]
3. MCK argue → PEERS(addressee), ID1(topic) | know | belief | failed then achieved
4. MCK discover{molecular_test [!P8: linkage mapping is research, not a test]; identity} → DIS(source, not_stated; bonds:benefit:intended) | identify | not_stated | achieved
5. MCK discover{molecular_test; disease} → FAMS(source, consent not_stated [!P10]), KN1(topic) | know | belief | achieved | caused_by 3
6. MCK reveal → PEERS(addressee), KN1(topic); MCK(affected; standing:benefit) — Time cover, coded as a self-patient [!P5]
7. (not_stated) reveal → AP(addressee; mind:benefit), KN1 | caused_by 5 ("having found the answer she sought")
8. (not_stated) care → AP(affected, agreed; life:benefit) — surgery, chemotherapy | heal | achieved | caused_by 2
