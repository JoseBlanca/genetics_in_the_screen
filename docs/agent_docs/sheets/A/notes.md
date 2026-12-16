# Notes on sheet A (conflicts)

Sources: `pipeline_spec.md` §1, §3, §5; `trial_plan.md` §5; `6_tensions_and_violations.md` draft 17
(Part I definitions, Part II rules); `1_foundations.md` (creators' view, evidence, units);
`2_facts.md` (field names); `3_judgements.md` §9.1, §15.2.

## Design choices

1. **Files.** Core `conflicts.md` (202 lines): creators' view (9 rules), decision key (Q0–Q8),
   thresholds (P1–P12), goods (one line each, plus non-goods, authority and legitimacy), the table
   of all entries with pole order, the violation↔tension pairs, every §10 test as a near-miss
   table row, the fields, evidence and units. Three appendices read on demand:
   `conflicts_appendix_MV_NV.md` (MV kinds and examples, the `vice` list, NV rules, fact pointers),
   `conflicts_appendix_MT.md` (each tension's situations, examples and fact pointers),
   `conflicts_appendix_WK_AC.md` (WK, the accounts, the four forces, fact pointers).
2. **Key order.** Unit/anthology first, then the presence threshold (it applies to every family,
   and is the most reliable cut), then §9's steps in the source order (accounts, NV, two-loss test,
   granted-both, further good). WK and MT-E3 are split off before the goods question, since their
   sides are not goods.
3. **Several goods on one pole** (MT-A2's veil "records every good"; MT-D4's received order "with
   belonging"; *Frankenstein*'s veil "record both goods") are written in `value` joined by `+` in
   the §2.1 order, so the core field stays one string and comparable. AC-H1's pole "records both"
   nature and nurture is `nature+nurture`.
4. **`bearers`** = the participants who act or argue for the pole; `[]` when no one does. This makes
   `mode` (which §11 calls "computed") readable from the bearers: same id on both poles = dilemma
   (if hesitation shown), different ids = opposition, one pole empty = implicit.
5. **`whose`** is a closed list, the union of §12's whose lists (agent's own, kin, partner, group,
   strangers, one person, many, future people, a made being), MT-A2's knowledge pole list, MT-C1's
   pole-2 list, and §2.1's holders of the received order (nature, God, tradition), plus
   `community`. `not_applicable` for MT-E3, WK and AC poles.
6. **Fields added in `other`** beyond §12's names, needed by the next layer or by the sources:
   `cited` (relations and abstract participants cited on a pole or the violation: `3_judgements.md`
   §9.1 carries judgements to them, and the core has no slot); `situation` for AC-G1/AC-G2
   (`made`/`lost`, `copy`/`changed`: defined in §6, not listed in §12, but `3_judgements.md` §15.2
   derives `identity_stance` only from made and copy); `whose` for MV and NV (§12 asks whose for
   welfare, belonging and esteem in every entry; MV/NV have no poles to hold it).
7. **Value spellings:** `received_order` (code `MV-received_order`); `pole_1`/`pole_2` for §12's
   `pole` answer (task's core); MT-C1 `user_relation`: `maker_owner` · `scientist` · `other` ·
   `not_stated` (the three user types of §4 MT-C1); MT-E3 `position`: `wronged` · `on_behalf` ·
   `wrongdoer`; `vice` values snake-cased, "gratuitous display of gore" as `gore_display`, `cowardice`
   added from §2.1 (failing to rise against tyranny), `none` as default.
8. **Mapping of `decided_by` to the forces** in the AC-H1 appendix (`upbringing`, `circumstances`
   → nurture; `will` → will; `chance` → luck): a reading of the definitions in §6 and `2_facts.md`
   §1.2, not a new rule; check it.
9. **Format convention:** every act cited on a pole or as a violation also appears in
   `evidence.actions`; every `other` key of the family is present with a sentinel.
10. **Example** in the format is *Jurassic Park*, which the design documents cite as an example
    (allowed by `trial_plan.md` §4); its ids and orders are invented and marked so.

## Rules of the sources left out, and why

- Part I's reasons, literature, history and grounding (§1.1, §2.1 sources, §2.2 Smith/Trivers,
  §4 Hierocles, Godwin, trolley, Jim, §7 discussion): no reasons in a sheet (`pipeline_spec.md` §3).
  The rules they carry are kept (e.g. §7's "outcome can mislead" as C7/C8).
- §1.3 tragedy and melodrama: "a reading, not a field"; nothing is coded (mode and `torn` cover it).
- §6 AC-H1 ideology: "a reading for the analysts, not a field"; one line kept (not recorded).
- §8 principles 1, 2 and 4 ("tensions, violations and prototypes are results of the analysis,
  never coded labels"; "the coding must record the information from which they can be found"; "may
  motivate a slot, never be one"): they address the fact and judgement coders of the earlier
  design. In the layered pipeline this pass codes the entries; see the contradiction below.
- §13 open decisions and §14 notes for the judgement coding: not coder material.
- Some examples of §3.1 (*Limitless*), the §4 cinema/mother illustration beyond one line, and the
  B3 philosophy cases: examples kept only where they mark a boundary.
- `1_foundations.md` units rules on `narrative_role`, pooling of units and work sets: facts or the
  derived pass, not the conflicts.
- Fact-coding evidence rules (one quote per action and slot, label rules for the five traits).

## Unclear or contradictory in the sources

1. **§8 principles 1–2 vs the pipeline.** §8.1 says tensions and violations are "never coded
   labels", while `pipeline_spec.md` §2 makes them the output of pass 2. I followed the pipeline
   spec (more specific to this task) and dropped the principles.
2. **Goods not in §2.1 named in the poles.** MT-A2's veil may keep "a promised privacy" or "a
   people's unity" (decision 11 still OPEN); MT-D1's first pole names "due"; MT-D1's second pole
   "bond". I mapped `bond` → `belonging` (§2.1 renamed bond to belonging), `due` → `esteem` (§2.1:
   fairness gives each their due, esteem's virtue), and privacy/unity → the nearest good
   (`freedom`, whose definition lists privacy; `belonging`) with a doubt. The privacy and unity
   mappings are my reading; the curator should rule.
3. **`whose` scope.** §12 asks whose only for welfare, belonging and esteem; §4 says every MT pole is
   "a good and whose good it is". I required `whose` on every MT pole (with `not_stated` allowed).
4. **Judgement-layer fields in the conflicts pointers.** §12 points MV-received_order, MT-A1 and
   MT-E3 to `fate_earned` and "changes of judgement on a participant", which are judgement outputs
   (`3_judgements.md` §12–13); in the layered order the conflicts coder does not have them. Kept as
   written in the appendices; the coder can only infer them from the dossier and the facts.
5. **`defies: norm`** (MT-D4 pointers) is marked "proposed" and is not in `2_facts.md`'s vocabulary.
6. **Mode, implicit:** "an implicit conflict in which the work grants the carried side nothing is a
   violation" reads oddly (one would expect the harmed side); I kept the wording.
7. **AC `answer`.** §12 says accounts record "the answer the story world bears out (`borne_out`)";
   the task's core sets AC `answer: not_applicable` and puts it in `borne_out`. Followed the core.
8. **Bearers of accounts** are not defined in the sources; I used who argues or acts for each
   account. AC acts carry nothing to the judgements (`3_judgements.md` §9.5), so this is harmless.
9. **MT-B1 `manner`** applies "when they are a group", but `others` distinguishes `community` from
   `strangers`, not group from individual; I set `not_applicable` unless the outsiders are a group.
10. **Earned against given**, when the work grants birth's claim: "MT-A1 or the account AC-H1",
    with no test to choose; left as written.
11. **Open decisions followed as written:** 10 (growth not recorded), 11 (promised privacy on the
    veil), 13 (AC-G2 pole order: body first).
12. **Rule 3 of the creators' view** says "`open` or no entry" when the view cannot be clearly
    inferred, without saying which; left to the coder (presence decides: present → `open`).
    Note: "present → `open`" is my reading of P12 (presence and answer apart), check it.
13. **Evidence relations.** `pipeline_spec.md` §5 lists relations in `evidence`; the task's core
    `evidence` has only actions and dossier, so relations go in `other.cited`.
14. **MT-B3 against "two against one"**: §10 says two against one is a count, so MT-B3, while §4
    defines MT-B3 as "one against many"; followed §10 (more specific).

## Round 2 edits (editor A)

Revised after round 1; see `runs/codification/trials/round1/editor_A/changes.md` (what changed and why) and
`runs/codification/trials/round1/editor_A/proposals.md` (rule changes for the curator, and clarifications applied
from the sources). Trial works removed from the examples; near-miss tests grouped by family; field
meanings in the core, value lists and defaults in the format only.

## Curator decisions of trial round 1 (applied 2026-12-15)

From `runs/codification/trials/round1/decisions.md` as decided: the scene test for a granted side (C6, P7, §6.2);
mockery (C10); the narrower genetic thread for conflicts (P0, Q1); accounts tested by the plot
(Q2); the person in a fit (Q3, §6.2); a made means of mass harm never released (P2, §6.2); split
violations by aim (P9); an institution's side (§6.4); MV `outcome` with `mixed` and `other.outcomes`,
`redeemed` and `no_ending` defined, NV `lost` (§7); NV with no harming act (E2); thin units (E4);
MV-belonging by anyone, AC-G1 `person` as someone, a plot fact inside a critic's sentence (appendices,
P1). Dropped from the format: `facets`, `authority`, `legitimacy`, and `whose` on MV and NV (so
design choice 6's MV/NV `whose` no longer holds); the legitimacy rules stay in §4. Decision 13
(AC-G2: body first) is now closed (point 11 above).

---

# Notes on sheet A (judgements, round 0)

Files: `judgements.md` (core, 250 lines), `judgements_appendix_readings.md` (worked readings of
directions and judgements, the two examples), `judgements_format.md` (schema, coder/script split,
derivation rules D1–D13, example). Sources: `3_judgements.md` draft 12 Part II (§6 and §18 left
out, as instructed), `1_foundations.md` (creators' view, evidence, units), `docs/rulings.md`
(recent sections), `6_tensions_and_violations.md` §12 and the conflicts input format,
`2_facts.md` (field names), `pipeline_spec.md` §3, §5.

## Design choices

1. **Key.** Per element: anthology → minimum set → is the element cited by a carrying entry →
   do the carrying entries agree (else clash) → does it clearly depart (override) → if not cited,
   minimum set or worth judging → fates → changes → directions → inputs → reading. Carry-over
   comes first because it is the most mechanical step; the override and the judged elements, the
   least reliable, come after.
2. **The coder never computes the derived values.** J §7 steps 7–8 (the analyst derives the
   portrayal and the stances) are replaced, as the task asks, by the script (format §4). The coder
   records only judgements, sources, directions, fates, changes, `analyst_reading`, and three
   small inputs the derivations need but cannot read from the files: `weighs_people_first`,
   `repents_after` (§15.3) and `main_aim` (§15.4).
3. **`not_judged` is never written:** an element absent from `judgements` is `not_judged`; this
   keeps the file small and makes "not looked at" unambiguous.
4. **A clash** is a `judged` element with entries listed (no fourth `source` value), so the
   three sources of J §8.2 stay as they are.
5. **Direction** is asked for actions, abstract participants and practitioners (J §7 step 6);
   relations and other participants take `not_applicable`. The tier of an element (D2) is then
   computed from its kind, with no extra field.
6. **Directions are strings** (`"+1"`, `"-1"`, `"0"`, `"not_applicable"`) so that the slot keeps one
   type and a sentinel.
7. **Examples** only from works the design documents cite; *Jurassic Park* and *The Bad Seed* as
   the worked examples (J §16).

## Unclear, in conflict, or interpreted (for the curator)

1. **Counting against discretion.** The stage 3 ruling (rulings, "After stage 3": *Warning Sign*)
   planned to compare a discretion variant and an emphasis variant against the count; draft 12
   keeps the mechanical tiers and threshold, and the task assigns them to a script. The sheet
   follows draft 12; the comparison is not built in. Worth confirming, given the curator's stated
   preference for judgement over counting.
2. **The target of the critique** (rulings, stage 3: a work-level field, "not yet in the
   format") is not in `3_judgements.md` Part II, so it is left out. Which pass records it (tags?)
   is undecided.
3. **`intervention_outcome`** (J §15.4) uses "mainly", "substantial", "none notable": judgement
   words. Because the task assigns §15.4 to the script, D10 counts the outcomes' valences over a
   defined set of actions (genetic actions, one `caused_by` step from them, and acts by or on a
   made being, R trial 2). The set and the count are my reading; the alternative is a coder value.
4. **`science_valence`** is defined (J §14.6) "from the judgements on genetic actions, their maker
   and sponsors, practices and knowledge", while §14.2 and §14.5 admit every element with a
   non-zero direction, genetic or not, and ideas. D4 uses §14.5 (every element with a numeric
   direction).
5. **Practitioners against the facts' "genetic".** `2_facts.md` §2.4 makes every act with
   `by_heredity: yes` genetic, so the dean barring a marriage for "tainted blood" would be a
   practitioner by D9, yet J §15.4 excludes "a participant who only holds views about heredity (a
   dean, a parent)". A rule is needed (proposal: exclude agents whose only genetic acts are
   `argue`, `reject` or `rule` done `by_heredity` with technique `none`).
6. **A participant whose judgement changes:** which value enters tier 3 and `framing`? J §13 says
   the carried value is the value "over the acts its entry cites", but not which value the
   portrayal reads. D1/D9 use `value` (the starting value).
7. **MV violators with `outcome: mixed`:** J §9.2 names `outcome: redeemed`; I read
   `outcomes[violator] = redeemed` as the same.
8. **What an MV cites besides acts:** J §9.1 carries to relations and abstract participants "it
   cites on a pole"; MV entries have `other.cited.violation`, which J does not mention. The sheet
   carries nothing to them; should a practice cited in a violation be `condemned`?
9. **One act on both poles of one entry** is not covered by J §9.3 (only a participant on both
   poles is). The sheet says: judge from the facts and write a doubt (the trial round 1 practice
   for edge cases), not a new rule.
10. **`what_makes_us` with differing AC-H1 entries and none central**, and **`identity_stance`
    with opposite entries and none central:** not settled by J §15.1–15.2; the script flags them.
11. **`identity_stance` precedence:** J §15.2's table gives `contested` for "an AC-G1 or AC-G2
    entry answered open", and the text says that when entries are borne out in opposite directions
    and one is central, it decides. When a secondary entry is `open` and a central one is borne
    out, the literal reading gives `contested`; D7 follows it. Check.
12. **`scientist_ethics`, change or tie-break?** J §15.3 says entries pointing both ways are
    settled by the central entry (tie → `conflicted`), and also that a scientist who violates and
    then repents changes from `indifferent` to `conflicted` "after the act of repentance". Only the
    coder can tell the order and give that act, so the sheet asks for `repents_after`; when it is
    given the script records a change, otherwise the tie-break. An MV `redeemed` with no
    `repents_after` is flagged.
13. **`research_purpose` with several classes:** J gives the "main one (the central entry's)"
    rule for `purpose_valence` only and no precedence among the classes. The format applies the
    coder's `main_aim` to both. `mastery` is mapped to `power` ("mastery for oneself"); "for
    oneself" cannot be read mechanically, so every `mastery` purpose maps to `power`. Check.
14. **`purpose_valence`** for `military`, `revenge` or `ideological` acts judged `unmarked`, or
    judged differently from each other: not stated; flagged.
15. **Units:** F Units pools only the portrayal; how the stances and the site fields pool for a
    series entry is not stated (flagged). The format asks for unit `kind` (`arc` · `episode`), which
    pooling needs and the facts may not record. `analyst_reading` per unit and for the whole entry:
    my reading of J §14.7 with F Units.
16. **Anthology:** J says nothing; F Units gives an anthology only its context and the conflicts
    give it no entries, so the sheet writes `judgements: []` and keeps the required
    `analyst_reading`.
17. **Evidence: labels.** `1_foundations.md`, Evidence (draft 4) says critics' labels "are evidence
    for the value judgement analysis"; the newer creators' view (rule 4) and J §8.2 say never a
    critic's sentence. The sheet follows the newer text; the Evidence section should be updated.
18. **Rules taken from outside `3_judgements.md`:** an `argue` by `the_work` is `endorsed`
    (`2_facts.md` §2.2, rulings C3); mockery as a cue (rulings, trial round 1, decision 5, stated for
    the conflicts but framed as a cue of the creators' view); `realism` never enters a judgement
    (`2_facts.md` §5). Check that they belong in the judgements sheet.
19. **Editorial points in the sources:** rulings.md repeats the section "Last two points of
    judgements §17 settled" twice; its older "Value judgements" section still names
    `heredity_stance`; `1_foundations.md`'s document table and map of terms predate the layered
    order; `6_tensions_and_violations.md` §14 ("a tension's answer is derived from pole-tagged
    judgements") is obsolete under the layered order and was ignored.

# Notes on sheet A (tags, trial)

Sources: `tags_review.md` (every tag and meaning), `pipeline_spec.md` §3–§4, `1_foundations.md`
(Evidence, Units), `runs/codification/trials/tags/tag_list.json`, `runs/codification/trials/tags/coder_format.md`. Where
`tags_review.md` gives no meaning (most content tags, `genetic_disease`, `gene_therapy`), the meaning
is taken from its named source `runs/archive/tags_vocabulary_draft.md` (trace `D`) or from the derivation
rule in `pipeline_spec.md` §4, written as what makes the tag `yes`; no tag added, dropped or renamed.

## Design choices

1. `tags.md`, 104 lines: general rules G1–G8, a three-question key, one row per tag (48) in the
   three groups of `tags_review.md`, five near-miss pairs. † marks the 20 tags derived in production;
   they are coded by the same rule.
2. **Definitions of derived tags follow their derivation**, so that the calibration compares like
   with like: `eugenics` needs selection for a population; `genetic_discrimination` includes made or
   mutant beings shown as a group set apart (`social_axis: minority_allegory`); `human_experimentation`
   needs the research to be shown as a wrong (it is derived from an MV entry); `dystopian_future`
   needs a future time and a genetic order imposed or normalised with unequal or imposed access.
3. **Series (G7):** `yes` if the tag holds for the continuing story or any genetic arc or
   stand-alone genetic episode the dossier describes. This matches the facts derivations ("any
   action of the work") rather than the pooled-vote rule of `1_foundations.md` Units, which is for
   judgements.

## Unclear or overlapping definitions (for the curator)

1. **`engineered_creatures` and accidental mutation.** "made or modified genetically": does an
   animal changed by radiation or a chemical accident, with no intended act, count? The sheet says
   it needs a human genetic act (engineering, cloning, hybridising, a mutagen experiment); a natural
   or accidental giant animal is `mutants` only. Also unclear: humans turned into creatures (*The
   Fly*), and made beings that are people (clones, replicants); the sheet keeps people who stay
   people out.
2. **`bioweapon` "organism":** does it cover engineered soldiers who are people? The sheet says no
   (`human_enhancement` + `military`); engineered animals built as weapons count.
3. **`heredity` and `dna_identification` both list paternity.** The sheet allows both: a test →
   `dna_identification`; the kinship driving events → `heredity`. A paternity test that matters
   will usually get both; tell us if one should win.
4. **`based_on_true_story` and `real_setting`.** It is derived from `based_on_real_events`; the
   sheet counts only a dramatised real story (`dramatised_real`), not fiction in a real historical
   frame (`real_setting`: *The Boys from Brazil*). If `real_setting` should count, the definition
   changes. `real_science` likewise excludes a real scientist in an invented plot.
5. **`teen` has no source value:** `audience` in `2_facts.md` §5 is `children` · `family` · `adult`,
   so `teen` cannot be derived from it as `pipeline_spec.md` §4 says. Either `audience` gains `teen`
   or `teen` is coded.
6. **`b_movie`** is partly a judgement: is a studio-made creature feature (*Deep Blue Sea*) a
   `b_movie` because it is a creature feature, or not because it is not low-budget? The sheet takes
   low budget as the core and excludes studio blockbusters; dossiers rarely state budgets, so
   expect low agreement.
7. **`twins`:** the draft said "twins or doubles"; `tags_review.md` says only `twins`. The sheet
   counts doubles only when the story treats them as twins, so a clone and its original is
   `cloning` alone.
8. **`mutants` / `evolution` / `human_enhancement`** overlap for "the next step of humanity" and for
   induced changes: the sheet uses intent (designed → `genetic_engineering`/`human_enhancement`),
   chance (→ `mutants`) and generations (→ `evolution`); several may hold.
9. **`gene_therapy` vs `genetic_disease`:** a non-genetic cure for a genetic disease (*Lorenzo's
   Oil*) is `genetic_disease` only, following the facts rule that such a drug is not genetic.
10. **`robots_ai` and biological androids** (*Blade Runner*'s replicants): the sheet sends flesh
    made beings to `cloning`/`engineered_creatures`, not `robots_ai`; the site's old usage may
    differ.
11. **Centrality of content tags in genetics-light works** (`investigators` in a procedural,
    `military` as background) remains the most judgement-laden rule; G2 lists the roles that count.
