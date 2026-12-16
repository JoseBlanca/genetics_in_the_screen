# Notes on sheet B (conflicts)

## Design choices

1. **Core plus three family appendices.** The core (`conflicts.md`, 224 lines in round 1) holds the ground rules,
   the creators' view, the decision key, thresholds, goods, the table of all entries with pole order,
   every §10 test, near misses and the fields. The appendices hold, per family, the typical
   situations (Part I §3–§6) and the "which facts show it" pointers (§12, "In the coding"), which the
   coder needs only once the key has chosen a family: violations (MV, NV, plus authority and
   legitimacy), MT, and WK + AC (with the §7 table).
2. **Key order.** Accounts and NV are asked first (as in §9.1), because they do not need the
   tension/violation judgement; WK is separated before the grant-both question because its sides are
   not goods. The MT sub-key places a pair by the §10 tests in a fixed order (E3, C1, A1, A2, then the
   "take the agent's own good out" test splitting D from B, then what the claim rests on, then what
   decides the sides). "First yes wins" applies to one pair; a second pair the work weighs goes to K7
   (a second entry). The order itself is a design choice; it does not change any test.
3. **One table of tests** (sheet §6), one line per §10 test, so a disagreement traces to one line.
4. **Near misses** (sheet §7) built only from examples the sources themselves give.
5. **Goods table** carries the definitions and the vice column together (§2.1 + §2.3), so `vice` needs
   no separate table.
6. **Format additions inside `other`** (allowed by the brief): `framing_disputed`, `authority`,
   `legitimacy` (all families); MV `claimed_good`, `vice`, `by_omission`, `outcome`, `torn`, `whose`,
   `cites`; NV `source`, `outcome`, `whose`, `cites`; MT/WK `remainder`, `facets`, `pole_cites`;
   `others`, `manner` (B1), `user_relation` (C1), `position` (E3); AC `pole_cites`. `pole_cites` and
   `cites` give the relations and abstract participants an entry cites, because `3_judgements.md`
   §9.1 carries judgements to them and `pipeline_spec.md` §5 lists relations in the evidence, while
   the fixed core has no slot for them. Relations have no id in the fact coding, so they are written
   `"A relation B"`.
7. **Value spellings.** Goods as ids (`received_order`; code `MV-received_order`); the MT answer
   `pole` split into `pole_1`/`pole_2` (as the brief's core requires; §4 says `answer_pole: first`);
   MT-E3 `position` `on behalf of the wronged` → `on_behalf`; MT-C1 user relation from the three cases
   of §4 MT-C1 → `maker_owner` · `scientist` · `anyone_else` · `not_stated`; AC-G1 poles `thing` ·
   `person`, AC-G2 `body` · `mind`; several goods on one pole joined with `+` (MT-A2 "every good the work
   gives for the veil", MT-D4 "with belonging", AC-H1 "the first pole records both").
8. **Sentinels chosen** where the sources give none: `vice` `not_stated` (field optional);
   `claimed_good` `none` (source says `none`); `authority` `none`; `legitimacy` `not_applicable`;
   `remainder` `not_applicable` unless the answer is a pole; `manner` `not_applicable` unless the
   outsiders are a group; facets `not_stated`; `whose` `not_applicable` for duties, ways and accounts;
   NV `violator: []`.
9. **`conflict` label always filled** (the brief's core), though §11/§12 ask for it only for repeats.
10. **Units and anthology.** The sources say how facts and judgements handle units, not conflicts;
    the sheet applies `1_foundations.md` "Units": run the key per unit, cite that unit's actions,
    anthology → no entries. This is a reading of F Units, not a rule of 6.

## Rules left out, and why

- §8.1–§8.2 ("tensions are results of the analysis, never coded labels"; "the coding must record the
  information from which they can be found") and §8.4 ("a tension may motivate a slot, never be
  one"): addressed to the designers of the fact layer; in the layered pipeline the conflicts pass
  does code entries, so a coder cannot apply them.
- §1.3 tragedy/melodrama, §6 ideology, §7 growth: kept only as "not fields, never coded".
- Part I reasons, sources and literature (Hegel, Haidt, Locke, Mencius …), and §13–§14 (open
  decisions, notes for judgements): not coder rules.
- §2.2 (the two duties) reduced to MT-E3's poles `punish` · `help`.
- §2.1 "Is each a good?", "Life as a person" and "Dignity, esteem and integrity" prose: reduced to the
  goods table and the §10 tests that carry the same distinctions.
- The §1.2 *Frankenstein* illustration and Maslow/Finnis checks: illustration only.
- Several examples per situation were cut to one or two to save lines; none carried a rule.

## Unclear or contradictory in the sources

1. **§8.1 against the pipeline.** "Tensions … never coded labels" contradicts the conflicts pass,
   which codes them (`pipeline_spec.md` §2). Followed the pipeline and §9.
2. **Goods named in pairs but missing from §2.1:** MT-D1 pole 1 "due"; MT-A2 veil "a promised
   privacy" and "a people's unity"; MT-D1 pole 2 "bond". The sheet allows `due`, `privacy`, `unity` as
   pole values and maps "bond" to `belonging`. Should "due" be esteem, privacy freedom, unity
   belonging? A curator ruling would close the vocabulary.
3. **`whose` vocabularies differ.** §12 gives own/kin/partner/group/strangers/one person/many
   people/future people/made being; §4 says whose in kinds B and D is relational (me, my own,
   others); MT-A2 and MT-C1 have their own lists; §2.1 gives nature/God/tradition for the received
   order. The sheet uses the §12 list (+ `community`, from MT-B1's facet) for B and D, and the special
   lists where 6 gives them. §12 makes `whose` required only for welfare, belonging and esteem, §4 says
   "each pole is a good and whose good it is": the sheet requires it for those three and for kinds B
   and D.
4. **`mode` "computed".** §11 calls mode computed but §12 lists it among recorded fields; the brief's
   core records it. The coder records it.
5. **Accepted natural death → MT-A1** (§3.2) versus MT-A1's threshold (§11: someone names the making
   as wrong in itself, or catastrophe follows): a death accepted (*Still Alice*) has no making. The
   sheet sends K3a to M3 and keeps the threshold; a coder may find no entry passes. Needs a ruling.
6. **MT-D2 and the B/D test.** §10's "kind B or kind D" lists D1, D3, D4 only; MT-D2 is reached through
   "D1 neighbours". The sheet's M6 includes D2.
7. **`defies: norm`** is a proposed fact value (§12 MT-D4); a fact coding may not contain it.
8. **AC-H1 `decided_by` mapping.** The fact slot `decided_by` (`upbringing`, `circumstances`, `will`,
   `chance`) is mapped in the appendix to nurture, nurture, will, luck; 6 says only that it "shows the
   forces at work". The mapping follows §6's definitions (nurture includes "any other circumstance"),
   but it is my reading.
9. **NV evidence of the threat.** §12 asks for the threat's `origin` and agents, but NV has no slot
   for the threat itself; the sheet cites its acts in `acts` and `evidence` and leaves `violator: []`.
10. **AC answer.** §12 records accounts' answer as `borne_out`; the brief's core fixes `answer:
    not_applicable` for AC. Consistent, noted for clarity.
11. **Open decisions applied as written:** decision 10 (growth not recorded), 11 (promised privacy as
    an MT-A2 veil good), 13 (AC-G2 pole order). Marked OPEN in the appendices where they bear.
12. **MT-B1 `manner`** "refines the answer" when outsiders are a group (§4), but §12 lists it as a
    field; the sheet records it as a field beside the answer.
13. **Legitimacy for MV.** §12 puts `authority`/`legitimacy` on "every entry" with `disputed` marked
    "(the tension)"; the appendix maps the three legitimacy violations to `denied`/`granted`, a
    reading of §2.1.
14. **Pole order for MT-B2** is "the claim the story raises first", the only pole order not fixed by
    the goods; it may lower agreement on pole-level measures.
15. **"Framing lines" and evidence.** 6 §11 says the dossier's framing lines carry nothing;
    `1_foundations.md` "Evidence" says a plot fact or dialogue line reported under "Framing" is
    evidence. The sheet reads 6 §11 as the dossier's readings and labels, and keeps plot facts and
    dialogue from any section as evidence.

## After round 1 (editor B, 2026-12-15)

Revised for round 2 from coders B1 and B2's work: the tests grouped by family with the near misses
folded into them (old §7 removed), a centrality procedure, mode read from the bearers, `whose`
glossed, thin-dossier fields marked ◦, legitimacy defined from 6 §2.1, examples naming trial works
replaced. Every change and its reason: `runs/codification/trials/round1/editor_B/changes.md`; rule changes proposed
to the curator: `runs/codification/trials/round1/editor_B/proposals.md`. Point 2 above ("due", "privacy", "unity") was
settled before round 1 (rulings, "Before trial round 1").

## Curator decisions on round 1 (applied 2026-12-15)

Applied from the curator's decisions on `runs/codification/trials/round1/decisions.md`, each with its `[6 §n]` trace:
a side is granted only in a scene of its own or by its loss shown as a loss (§1, K5, §6.2, MT-C1),
replacing "a dispute the work lets stand = yes"; mockery (§1); the genetic thread narrowed for
conflicts (§3, K1); "tested" defined (K2); a person harming without will (K3, §6.2); a means of mass
harm built but never released (K6); violations split by aim (K7); an institution's or state's side
(§6.3); MV `outcome` adds `mixed` with `outcomes`, and defines `redeemed` and `no_ending`; NV `lost`;
NV `acts: []` with counter-acts and a dossier line; thin units (§0); "no value fits" (§8); MV-belonging
by anyone, AC-G1 `person` as someone, plot facts inside a critic's sentence (appendices, §0).
Dropped from the format: `facets`, `authority`, `legitimacy`, and `whose` on MV and NV; the legitimacy
rules stay in the violations appendix. Decision 13 (AC-G2 pole order, point 11 above) is closed: body first.

# Notes on sheet B (judgements, round 0, 2026-12-15)

Files: `judgements.md` (core, 250 lines), `judgements_appendix_directions.md` (the worked readings of
`3_judgements.md` §14.2–14.4, read on demand), `judgements_format.md` (the analyst's file, the
script's file and the derivation table D1–D21).

## Design choices

1. **Key order.** J1–J6 run per element, the most mechanical questions first: is it cited by an
   entry (J1), do two entries clash (J2), does the family carry a value (J3), is the violator
   redeemed (J4), does it depart from its conflict (J5, the only judgement in the carry-over), and
   only then the minimum set and the analyst's choice (J6). Directions have their own key D1–D7,
   ordered so that the rules that give `0` whatever else holds come first (plot device, the "0 as a
   rule" list, ideas and `argue`), then the antagonist's attack (D4) before the general purpose
   question (D5), since D5 alone would read the *Children of Auron* acts as "keeps it going". The
   order is a design choice; each line keeps its source.
2. **What the coder records and what the script derives.** The analyst records judgements,
   directions, fates, changes, `analyst_reading`, and two new inputs per scientist: `weighs_people_first`
   (step 3 of §15.3, which needs judgement) and `turn_after` (the act of repentance, which §15.3
   needs as the `after` of the change). Everything in §14.5–14.6, §15.1–15.4 and the series pooling
   is derived (format D1–D21). The carry-over pre-fill (§9.7) is mechanical too, but §7 gives it to
   the analyst; the validator recomputes it (format §2, checks).
3. **Top-level fields as in `pipeline_spec.md` §5:** `judgements`, `fates`, `changes`, `directions`,
   `analyst_reading`, `doubts`; plus `units`, `scientists`, `proposals`. Directions sit in their own
   list (the spec's choice), keyed by element and ref.
4. **`central_conflict` (§6) and stated intent (§18) left out**, as the brief says.
5. **Entry reference** `{"code", "conflict"}`, the spec's "entry code with its `conflict` label".
6. **The input conflicts format** is the one in `runs/codification/trials/judgements/conflicts_input_format.md`
   (format A: `answer` `pole_1`/`pole_2`, `other.cited` with `pole_1`, `pole_2`, `violation`); the
   sheet's §3 reads that format, not sheet B's (`pole_cites`).

## Unclear, in conflict, or interpreted (with the sections)

1. **A bearer of both poles under `no_ending`.** §9.3 says `no_ending` carries nothing, and also that
   a bearer of both poles is `contested` "whatever the answer" (and the §9.7 table lists both rows).
   The sheet follows "whatever the answer" (J3, §4). A ruling would settle it.
2. **WK, a bearer of both ways.** §9.4 has no rule; applying the pole rules would give one entry two
   values. The sheet says: judge from the facts, add a doubt. Proposal: extend the MT rule to WK
   (§2 says WK "works like a tension").
3. **MV `cited` relations and abstract participants.** §9.1 carries cited relations and abstract
   participants "on a pole"; §9.2 is silent on those an MV cites. The sheet carries nothing from
   them (judged from the facts).
4. **Redeemed violator with `outcome: mixed`.** §9.2 reads `outcome: redeemed`; with several
   violators of different fates, the sheet reads each violator's own value in `outcomes`.
5. **Override values in §5.** §10 lists the cases ("good science, bad scientist"; a practitioner of
   the endorsed pole shown as cruel) without the new value; the sheet writes "`condemned` or
   `contested`", which is my reading.
6. **Judging central practitioners.** §15.4 derives `framing` from the participant's judgement, but
   §8.3 does not require practitioners to be judged (only "usually deserve a look"). The sheet asks
   the analyst to judge every agent or instigator of a genetic act cited in a central entry or in
   the minimum set, so the script has what it needs; otherwise `framing` is `not_applicable` (D14).
   This is a new obligation drawn from §15.4: please confirm.
7. **Which value of a changing participant enters the portrayal and `framing`.** §13 records
   changes; §14.5 and §15.4 do not say whether the starting or the final value counts. The script
   uses the recorded (starting) value (D1). A redeemed violator (condemned, then endorsed) would
   enter as condemned; the final value may be closer to how the work leaves them.
8. **`science_valence` versus the tiers.** §14.6 names "genetic actions, their maker and sponsors,
   practices and knowledge"; §14.5 and §14.2 put every action with a non-zero direction (genetic or
   not) in tier 1, and ideas in tier 2. The derivation follows §14.5.
9. **`what_makes_us` with several AC-H1 entries, none central and differing:** §15.1 covers only
   the central cases; D6 gives `open`.
10. **`identity_stance`.** The §15.2 table does not say what an `open` entry does beside a settled
    central one, nor what entries in opposite directions with none central give. D7: any `open` →
    `contested`; opposite with no single central → `contested`. The first row joins AC-G1 and AC-G2
    with ";": read as "either maps to `person_defines`".
11. **`scientist_ethics` changes.** §15.3 says a scientist who violates and then repents "starts
    `indifferent` and changes to `conflicted`, `after` the act of repentance"; the entries do not
    carry that act's order, so the analyst records `turn_after`. When both a violation and a
    dilemma exist without a recorded turn, the tie rule gives `conflicted`.
12. **Practitioners in the backstory** "count when the story says what they wanted or how it
    presents them" (§15.4): D9 reads this as a stated purpose or motive on their genetic acts, or a
    judgement of them.
13. **Central practitioners "usually 1 to 3, at most 5"** (§15.4): no rule picks among more than
    five; D10 lists them all and flags the work for the curator.
14. **`role`, "a genetic act on a product or with it"** (§15.4): read as a patient whose `origin`
    is made (assisted, selected, cloned, engineered, assembled) or technique `biologic`. `confine`
    and `rule` by a maker are not in the list and give no role.
15. **`research_purpose` and `purpose_valence`.** The mapping gives several aims to one
    practitioner (Wu: `contain` → benevolent, `spectacle` → commercial). D12 keeps a list. "The main
    one (the central entry's) decides; `mixed` only when both carry real weight" is read in D13 as:
    the aims of acts cited by a central entry, `mixed` if those still point both ways. `neutral`
    aims are taken as not pointing. For `military`, `revenge` and `ideological` aims whose acts carry
    different judgements, no rule; D13 would need one (proposal: `mixed`).
16. **`intervention_outcome` is a count, and counts mislead.** "Mainly", "substantial" and "none
    notable" (§15.4) are judgement words; the brief puts §15.4 with the script, so D17 counts
    patient outcomes (weight 1 each, threshold a third). On the *Jurassic Park* facts of `2_facts.md`
    §7 the count gives `mixed` (the dinosaurs breeding and being freed count as benefits, from the
    patient's side) where any reader says `negative`. The curator prefers judgement to counting
    (stage 3 ruling on *Warning Sign*). **Proposal:** make `intervention_outcome` an analyst value
    under the §15.4 definition, with one reason line, or count only harms and benefits to
    participants other than the products themselves. Either is a rule change for the curator.
17. **Series pooling** (`1_foundations.md`, Units) is defined for positive/negative/mixed/neutral
    values. D20 pools only `science_valence` and `overall_portrayal`; how `what_makes_us`,
    `identity_stance`, `intervention_outcome` and the practitioners pool is not stated.
18. **Anthology works.** `1_foundations.md` Units says an anthology gets only its context, while
    §15.4 gives anthology a `confidence` (medium), implying derived values. The sheet gives no rule;
    a coder would leave every list empty and write a doubt. Proposal: an anthology gets
    `judgements: []`, an `analyst_reading` and the derived defaults (`neutral`, `none`, `unmarked`).
19. **Stale pointers in the sources:** §7 points to "the adjudicated entries of
    `6_tensions_and_violations.md` §12"; `6_tensions_and_violations.md` §14 still says "a tension's
    answer is derived from pole-tagged judgements", which the layered order reverses; the ruling
    "Last two points of judgements §17 settled" appears twice in `docs/rulings.md`; the rulings'
    "Value judgements" section still names `heredity_stance`, retired on 2026-12-15. None changed a
    rule in the sheet.
20. **"An idea the story bears out → usually endorsed"** (sheet §6) comes from `2_facts.md` §1.2,
    not from `3_judgements.md`; *The Bad Seed* example (§16) applies it.

# Notes on sheet B (tags, trial draft 1, 2026-12-16)

`tags.md`, 104 lines. Definitions from `tags_review.md`; where it gives no meaning (`cloning`,
`genetic_disease`, `gene_therapy`, most content tags) the sheet takes it from `pipeline_spec.md` §4,
`2_facts.md` §5 or the draft list (`runs/archive/tags_vocabulary_draft.md`), marked by source.

## Design choices

1. A four-step key per tag (contains it, central, not excluded, else doubt), then one table per
   group with a "Not" column giving the most likely confusion and the tag it goes to.
2. Centrality: themes by the rubric's rule (drives an event or is an explicit subject); content
   "acts in the main plot, is where the main action happens, or the plot turns on it";
   `post_apocalyptic` may hold by setting alone (the rubric's exception).
3. Evidence for `b_movie`, `children_family`, `teen` is a production fact the dossier states, since
   these tags are about the work as made and the story rule of `1_foundations.md` gives no evidence
   for them.
4. Series: `yes` if central in the continuing story or in any described arc or stand-alone episode
   (a reading of `1_foundations.md`, Units, which says how facts and judgements pool units, not tags).
5. Five near-miss pairs, all from works cited in the design documents and not in the trial lists.

## Unclear or overlapping definitions (with the tags)

1. **`heredity` / `dna_identification`:** both list paternity. The sheet gives a DNA test used to
   identify to `dna_identification` and the blood tie as a plot element to `heredity`; a paternity
   plot with a DNA test may be both. A ruling would help.
2. **`heredity` / `nature_nurture`:** every `nature_nurture` work also has heredity in the plot; the
   sheet lets both be `yes`. If `heredity` is meant for works without the nurture question, say so.
3. **`engineered_creatures`:** "made or modified genetically" leaves open (a) hybrids made by
   surgery (*The Island of Dr. Moreau* before the 1996 version), (b) animals mutated by accident
   (radiation, a spill), (c) a person turned into a creature (*The Fly*). The sheet takes (c) as
   yes (a hybrid) and sends (b) to `mutants`; (a) is left to the coder's doubt.
4. **`gmo` "for industry":** unclear whether a pharma company's production organisms (*Splice*'s
   protein-making hybrids), park attractions or lab animals count. The sheet reads it as organisms
   made as products (food, farming, materials, drugs), not research subjects, weapons or shows.
5. **`twins`:** `tags_review.md` gives no meaning; the draft said "twins or doubles". The sheet
   counts a same-age clone met as a double (*The 6th Day*), not a clone born later. Clone films
   could make `twins` overlap heavily with `cloning`; the curator may prefer natural twins only.
6. **`robots_ai`:** biological made people the dossier may call "androids" (*Blade Runner*'s
   replicants). The sheet says `no` unless shown as machines; needs a ruling.
7. **`b_movie`:** "low-budget genre film, creature feature, made-for-TV monster film" can be read
   as three alternatives (any creature feature) or as kinds of low-budget film. The sheet takes the
   second (a studio creature film is `no`). Dossiers seldom state budgets, so this tag may rest on
   critics' genre labels; expect low agreement.
8. **`based_on_true_story` / `real_science` / `nazi`:** the derivation from `based_on_real_events`
   does not say whether `real_setting` (fiction in a real frame: Nazi science) counts. The sheet says
   only `dramatised_real`. `real_science` includes documentaries, which `0_scope.md` may exclude.
9. **`gene_therapy`:** `pipeline_spec.md` §4 derives it from technique `biologic` or `engineering`
   on a patient to treat, so an enzyme or vaccine treatment (*Extraordinary Measures*) is `yes`;
   hand coders will read "gene therapy" narrowly. The sheet follows §4; calibration will show the gap.
10. **`human_experimentation` / `animal_experimentation`:** derived from MV-dignity or MV-welfare
    with a subject used in research, i.e. only when the work condemns it; the tags say "without valid
    consent" and "ethically questioned". A consented but harmful trial, or a questioned but
    uncondemned one, can differ between hand and derived values.
11. **`eugenics` / `predictive_testing` / `genetic_discrimination`:** *GATTACA*-like worlds where
    selection is private but general sit between eugenics (population) and individual testing. The
    sheet lets the coder tag all three when the work shows a society shaped by selection.
12. **`dystopian_future`:** the derivation (future time, regime imposed or normalised, access unequal
    or imposed) is genetic; a non-genetic oppressive future (*Divergent*'s factions are partly
    genetic) may differ. The sheet codes any oppressive future order.
13. **`zombies` / `vampires_werewolves`:** infected hosts the work calls vampires (*I Am Legend*'s
    source) are placed by the work's own name; works vary.
14. **`military` / `bioweapon`:** an army that holds a pathogen makes both; the sheet keeps them
    independent.
