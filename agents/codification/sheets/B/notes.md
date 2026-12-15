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
replaced. Every change and its reason: `trials/round1/editor_B/changes.md`; rule changes proposed
to the curator: `trials/round1/editor_B/proposals.md`. Point 2 above ("due", "privacy", "unity") was
settled before round 1 (rulings, "Before trial round 1").

## Curator decisions on round 1 (applied 2026-12-15)

Applied from the curator's decisions on `trials/round1/decisions.md`, each with its `[6 §n]` trace:
a side is granted only in a scene of its own or by its loss shown as a loss (§1, K5, §6.2, MT-C1),
replacing "a dispute the work lets stand = yes"; mockery (§1); the genetic thread narrowed for
conflicts (§3, K1); "tested" defined (K2); a person harming without will (K3, §6.2); a means of mass
harm built but never released (K6); violations split by aim (K7); an institution's or state's side
(§6.3); MV `outcome` adds `mixed` with `outcomes`, and defines `redeemed` and `no_ending`; NV `lost`;
NV `acts: []` with counter-acts and a dossier line; thin units (§0); "no value fits" (§8); MV-belonging
by anyone, AC-G1 `person` as someone, plot facts inside a critic's sentence (appendices, §0).
Dropped from the format: `facets`, `authority`, `legitimacy`, and `whose` on MV and NV; the legitimacy
rules stay in the violations appendix. Decision 13 (AC-G2 pole order, point 11 above) is closed: body first.
