# Judgements format (B)

Two files per work. The analyst writes `<imdb_id>.judgements.json` (the coder-recorded values); a
script writes `<imdb_id>.derived.json` from it, the conflict entries and the fact coding
[S §2] [S §5]. No `null` anywhere: every field takes a value or its sentinel; empty lists are `[]`.
Every reference is an id: participant ids and action `order`s from the fact coding, relations
written `"A relation B"` with the fact coding's ids and relation name, entries as
`{"code": …, "conflict": …}` exactly as in `<id>.conflicts.json`.

## 1. Who records what

| Value | Recorded by | Source |
|---|---|---|
| element judgements, with `source`, entries, `carried_value`, `clash`, `minimum_set`, reason, evidence | analyst | [3 §8–§11] |
| directions toward each field that drives the story, with reason | analyst | [3 §14.1–14.4] |
| `fate_earned`, `fate_just` | analyst | [3 §12] |
| changes of a participant's judgement | analyst | [3 §13] |
| scientists' inputs: `expertise`, `fields`, `weighs_people_first`, `turn_after`, `description` | analyst | [3 §15.3] step 3, changes |
| `intervention_outcome`, per field, with reason | analyst | [3 §15.4] [R trial 2] |
| `portrayal`, per field (that of `genetic` = `science_valence` = `overall_portrayal`), with reason | analyst | [3 §14.6] |
| `doubts`, `proposals` | analyst | [3 §10] [F principle 4] |
| contributions, tiers: the count (`count_check`), a check only | script | [3 §14.5] |
| `what_makes_us`, `identity_stance`, `scientist_ethics` | script | [3 §15.1–15.3] |
| practitioners (`central`, `role`, `research_purpose`, `purpose_valence`, `framing`, `affiliation`, `rationale`), `nature_nurture`, `confidence` | script | [3 §15.4] |
| series pooling; lists for the curator | script | [F units] [3 §10] [3 §14.7] |

## 2. `<imdb_id>.judgements.json` (analyst)

```
{
  "imdb_id": "tt…",
  "analyst": "<run id>",
  "units": [],                         // [] unless coded in units: [{"label": "Asgard", "kind": "arc"|"episode"}]
  "judgements": [ <judgement>, … ],
  "directions": [ <direction>, … ],
  "fates": [ <fate>, … ],
  "changes": [ <change>, … ],
  "scientists": [ <scientist>, … ],
  "intervention_outcome": [ {"field": <field>, "value": "positive"|"negative"|"mixed"|"neutral"|"not_applicable", "reason": "one line"} ],   // one per driving field
  "portrayal": [ {"unit": "not_applicable"|<label>, "field": <field>, "value": "positive"|"negative"|"mixed"|"neutral"|"not_applicable", "reason": "two or three sentences"} ],
  "doubts": [ "one line each" ],
  "proposals": [ {"slot": …, "term": …, "definition": …, "why": …} ]
}
```

`<field>`: a field the fact coding's `fields` says drives the story (in units, the unit): `genetic` ·
`reproductive` · `medical` · `medical_research` · `psychiatric` · `psychological` · `mind_not_stated` · `veterinary` · `nature_study` · `nature_practice`; `none`
only where no field drives it (then `not_applicable`).

`<judgement>`, every key always present:

| Key | Values (sentinel) |
|---|---|
| `element` | `action` · `participant` (concrete or abstract) · `relation` |
| `ref` | action `order` (integer) · participant id · `"A relation B"` |
| `unit` | unit label (`not_applicable`) |
| `value` | `endorsed` · `condemned` · `contested` · `unmarked` (an unlisted element is `not_judged`) |
| `source` | `carried` · `overridden` · `judged` |
| `entries` | the entries that carry it (carried, overridden) or that clash (judged with `clash: yes`) (`[]`) |
| `carried_value` | the pre-filled value when `overridden` (`not_applicable`) |
| `clash` | `yes` when two entries carried different values (then `source: judged`) (`no`) |
| `minimum_set` | `yes` · `no` |
| `reason` | one line; required when `overridden` or `clash: yes` (`none`) |
| `evidence` | `{"actions": [orders], "relations": ["A relation B"], "dossier": [≤ 1 quote]}`; may be all `[]` only when `carried` |

`<direction>`: `{"element": "action"|"participant", "ref", "unit", "field": <field>, "direction": 1|0|-1, "reason": "one line"}`.
One per judged action, judged abstract participant, and judged practitioner (sheet §9 defines it), for
each field that drives the story (`0` toward a field it says nothing about);
none for relations or other participants.

`<fate>`: `{"participant", "unit", "ending_action": order, "fate_earned": "yes"|"no"|"unmarked",
"fate_just": "yes"|"no"|"unmarked", "entries": [entries used as evidence], "evidence": {…}}`.

`<change>`: `{"participant", "unit", "value", "after": order, "because_of": [orders and/or "development"] | ["not_stated"]}`.
The participant's judgement record holds its starting value.

`<scientist>` (each participant with `expertise` scientist or clinician, and each practitioner as the sheet §9 defines it):
`{"participant", "unit", "fields": [the driving fields they are a practitioner of, or "none"; two records, one with `medical` and one with `medical_research`, for a person who does both, each with "presented": "endorsed"|"condemned"|"contested"|"unmarked"], "weighs_people_first": "yes"|"no"|"not_shown"|"not_applicable", "turn_after": order|"none", "expertise": ["<the fact coding's list, copied: scientist, clinician, lay, …>"], "description": "three to six sentences with source labels (sheet §10), or not_applicable", "evidence": {…}}`.

**Checks** (`runs/shared/code/validate_coding.py`, before any agreement is computed [S §5]): every ref exists
in the facts; every entry exists in the conflicts file; a `carried` or `overridden` value's
`carried_value` matches what the entries carry by the table of sheet §4 (recomputed); every
minimum-set element is listed [3 §8.3]; every judged action and abstract participant has a
direction toward each driving field; every `overridden` and clash has a reason; no ref appears twice in one unit.

## 3. `<imdb_id>.derived.json` (script)

```
{
  "imdb_id": "tt…",
  "by_field": [ {"field", "count_check", "portrayal", "intervention_outcome", "working"} ],   // one per driving field
  "count_check": "positive"|"negative"|"mixed"|"neutral",   // of `genetic`: the count (D1–D4), a check
  "science_valence": "positive"|"negative"|"mixed"|"neutral",   // = the analyst's portrayal of `genetic`; not_applicable when it does not drive the story
  "overall_portrayal": same,
  "working": {"tier": 1|2|3|"none", "pos": n, "neg": n, "elements": [refs counted]},
  "what_makes_us": "nature"|"nurture"|"luck"|"will"|"together"|"not_nature"|"open"|"none",
  "identity_stance": "origin_defines"|"person_defines"|"contested"|"unmarked",
  "scientist_ethics": [ {"participant", "value": "scrupulous"|"conflicted"|"indifferent"|"unmarked",
                         "changes": [ {"value", "after"} ]} ],
  "practitioners": [ {"participant", "field": <field>, "central": "yes"|"no", "role", "research_purpose": [aims],
                      "purpose_valence", "framing", "affiliation", "rationale": [refs]} ],
  "nature_nurture": "nature"|"nurture"|"luck"|"will"|"both"|"not_applicable",
  "confidence": "high"|"medium"|"low",
  "by_unit": [],                       // per unit: the same keys plus "unit", "kind", "count_check"
  "for_curator": {"overrides": [refs], "clashes": [refs], "reading_differs": "yes"|"no"}
}
```

### Derivation rules

D1–D5, D9–D17 and D20–D21 are run once for each field that drives the story, on that field's directions
and actions (facts `field`); where a rule says "genetic", it is the field's. The values without a field at
the top of the file are those of `genetic`, so that they mean what they always did [shared §1, §5].

| # | Value | Rule | Source |
|---|---|---|---|
| D1 | tiers | tier 1: judged actions with direction ≠ 0; tier 2: judged abstract participants (facts `abstract`: practice, knowledge, idea) with direction ≠ 0; tier 3: judged concrete participants with a direction ≠ 0. A participant's recorded `value` (its starting value) is used; `changes` are not read | [3 §14.5] |
| D2 | weights | per element: `endorsed` → +direction; `condemned` → −direction; `unmarked` → nothing; `contested` → 1 to `pos` **and** 1 to `neg`. A positive result adds to `pos`, a negative one to `neg` (absolute) | [3 §14.5] [R rubric five points, 1] |
| D3 | deciding tier | the first tier (1, 2, 3) with `pos + neg > 0`; none → `neutral` | [3 §14.5] |
| D4 | `count_check` | in the deciding tier: `mixed` if `min(pos, neg) ≥ (pos + neg) / 3`; else `positive` if `pos > neg`, `negative` if `neg > pos` | [3 §14.5] [R stage 1] |
| D5 | `science_valence`, `overall_portrayal` | = the analyst's `portrayal` (per unit and whole entry); D20's pooling applies only to `count_check` | [3 §14.6] |
| D6 | `what_makes_us` | AC-H1 entries of the unit: none → `none`; all with one `borne_out` → it; differing → the central entry's; more than one central and differing → `open` | [3 §15.1] |
| D7 | `identity_stance` | entries AC-G1 with `situation: made` and AC-G2 with `situation: copy` only. Each maps: G1 `pole_2` (person) or G2 `pole_2` (mind) → `person_defines`; G1 `pole_1` (thing) or G2 `pole_1` (body) → `origin_defines`; `open` → `contested`. None → `unmarked`; any `open` → `contested`; all one way → that; opposite ways → the central entry's if only one is central, else `contested` | [3 §15.2] [R tension review, AC-G2 body first] |
| D8 | `scientist_ethics` | (for a person with two records, treating and research, each counts the entries whose acts are of its field) for each scientist or clinician who does the work of a driving field (else `not_applicable`): (1) an MT entry with `mode: dilemma` and the participant among the bearers of both poles, or an MV with the participant as violator and `torn: yes` → `conflicted`; (2) an MV with the participant as violator, `torn: no` → `indifferent`; both kinds present → the central entries decide, a tie (or none central) → `conflicted`; (3) neither, `weighs_people_first: yes` → `scrupulous`; (4) else `unmarked`. If (2) applies and `turn_after` ≠ `none` (an MV `redeemed`, or a later dilemma or regret): starts `indifferent`, one change to `conflicted` `after: turn_after` | [3 §15.3] |
| D9 | practitioner | a participant among the `agents` or `instigator` of a genetic action (genetic as computed by [2 §2.4]; in the other fields, by `field`) whom the analyst records as a practitioner (a `scientists` row in the unit not `not_applicable`; sheet §9); a group acting as one is one practitioner; a backstory-only practitioner counts when its genetic acts state a purpose or motive, or it is judged | [3 §15.4] |
| D10 | `central` | `yes` when one of its genetic acts is cited (`acts`, pole `acts`) by a `central` entry or has `minimum_set: yes`; more than 5 → a line in `for_curator` | [3 §15.4] |
| D11 | `role` | agent of `create` or `modify` → `creator`; agent of a genetic `use`, `free`, `damage` or `care` whose patient is a product (origin `assisted`, `selected`, `cloned`, `engineered`, `assembled`) or with technique `biologic` → `deployer`; in the other fields, agent of a `care`, `modify`, `use`, `confine`, `damage`, `prevent` or `discover` of the field → `deployer`, of a `create` → `creator`; both → `creator_and_deployer`; instigator only → `sponsor` | [3 §15.4] |
| D12 | `research_purpose` | from the purposes and motives of its genetic acts (every aim that applies): `heal`, `protect`, `relieve`, `contain`, motive `compassion` → `benevolent`; `weapon` with `affiliation: military` → `military`, otherwise → `malevolent`; motive `cruelty` → `malevolent`; `punish`, motive `redress` → `revenge`; motive `wealth`, purposes `spectacle`, `spare_parts`, `food`, `labour`, `material` → `commercial`; `control`, motive `power`, `mastery` for oneself → `power`; `know`, motives `curiosity`, `ambition` → `curiosity`; `bond`, `reproduce`, `replicate`, motive `love` → `personal`; `shape_heredity`, motive `belief` → `ideological`; none → `not_stated` | [3 §15.4] |
| D13 | `purpose_valence` | per aim: `benevolent` → `positive`; `commercial` → `negative` (with `benevolent` → `mixed`); `malevolent`, `power` → `negative`; `curiosity`, `personal` → `neutral`; `military`, `revenge`, `ideological` → the judgement of the acts with that aim (`endorsed` → `positive`, `condemned` → `negative`, `contested` → `mixed`); `not_stated` → `not_applicable`. Aims pointing both ways (positive and negative): use the aims of its acts cited by a central entry; still both ways → `mixed` | [3 §15.4] [R rubric five points, 2] |
| D14 | `framing` | its participant judgement: `endorsed` → `hero`; `condemned` → `villain`; `contested` → `ambivalent`; `unmarked` → `neutral`; not judged → `not_applicable`; for a person with two records, treating and research, its `presented` | [3 §15.4] |
| D15 | `affiliation` | facts: `civil_government` → `government`; `medical_institution` → `medical`; `independent`, `not_applicable` → `independent`; `family`, `community` → `other`; the rest by name | [3 §15.4] [2 §1.1] |
| D16 | `rationale` | the entries and judgement refs D10–D14 used | [3 §15.4] |
| D17 | `intervention_outcome` | recorded by the analyst (sheet §10), not derived | [3 §15.4] |
| D18 | `nature_nurture` | only for titles in scope group `nature_nurture` (else `not_applicable`): `what_makes_us` `nature` → `nature`, `nurture` → `nurture`, `luck` → `luck`, `will` → `will`, `together` → `both`, `not_nature` → `not_nature`, `none`/`open` → `not_applicable` | [3 §15.4] [R rubric five points, 3] |
| D19 | `confidence` | `coding_basis`: `complete` → `high`; `anthology`, `minor` → `medium`; `thin` → `low` | [3 §15.4] |
| D20 | units | D1–D17 per unit; the series' `science_valence` and `overall_portrayal`: each arc one vote, all episodes together one vote (their own pooled value, same rule); neutral and mixed votes set aside; among positive and negative votes `mixed` if the smaller side has ≥ a third, else the larger; no positive or negative vote → `mixed` if any vote is mixed, else `neutral` | [F units] [R rubric five points, 4] |
| D21 | `for_curator` | every `overridden` judgement, every `clash: yes`, and `reading_differs: yes` when `count_check` ≠ the analyst's `portrayal` (per unit) | [3 §10] [3 §14.7] |

D1 (starting value), D9 (backstory), D11 ("on a product"), D13 (both ways), D14 (not judged), D17
(counting) and D20 (which values are pooled) are readings of terse rules in the judgements
document; the table states them in full.

## 4. Example (abridged *Jurassic Park*, from `2_facts.md` §7 and `3_judgements.md` §16)

Facts ids: HA Hammond (protagonist, assumed), WU Wu (scientist), IG InGen, DN dinosaurs, MA Malcolm
(scientist), NE Nedry (antagonist, assumed), VI visitors, EM embryos, PK the park, ID "life cannot be
contained". Entries: MT-A1 "the park's making" (central; pole 1 bearers MA, acts 3, 7, cited ID;
pole 2 bearers HA, IG, WU, acts 1, 2; HA also acts on pole 1; answer `pole_1`); MV-possession
"Nedry's theft" (violator NE, act 4, `outcome: defeated`).

```json
{
  "imdb_id": "tt0107290",
  "analyst": "example",
  "units": [],
  "judgements": [
    {"element": "action", "ref": 7, "unit": "not_applicable", "value": "endorsed", "source": "carried",
     "entries": [{"code": "MT-A1", "conflict": "the park's making"}], "carried_value": "not_applicable",
     "clash": "no", "minimum_set": "no", "reason": "none", "evidence": {"actions": [], "relations": [], "dossier": []}},
    {"element": "participant", "ref": "HA", "unit": "not_applicable", "value": "contested", "source": "carried",
     "entries": [{"code": "MT-A1", "conflict": "the park's making"}], "carried_value": "not_applicable",
     "clash": "no", "minimum_set": "yes", "reason": "none", "evidence": {"actions": [], "relations": [], "dossier": []}},
    {"element": "action", "ref": 1, "unit": "not_applicable", "value": "condemned", "source": "overridden",
     "entries": [{"code": "MT-A1", "conflict": "the park's making"}], "carried_value": "contested",
     "clash": "no", "minimum_set": "no",
     "reason": "the work condemns the act itself: it brings the deaths (5-6), for spectacle and profit, against the warning (3)",
     "evidence": {"actions": [1, 3, 5, 6], "relations": [], "dossier": []}},
    {"element": "action", "ref": 4, "unit": "not_applicable", "value": "condemned", "source": "carried",
     "entries": [{"code": "MV-possession", "conflict": "Nedry's theft"}], "carried_value": "not_applicable",
     "clash": "no", "minimum_set": "no", "reason": "none", "evidence": {"actions": [], "relations": [], "dossier": []}},
    {"element": "action", "ref": 6, "unit": "not_applicable", "value": "unmarked", "source": "judged",
     "entries": [], "carried_value": "not_applicable", "clash": "no", "minimum_set": "yes",
     "reason": "an instinctive attack; the work judges the acts that led to it",
     "evidence": {"actions": [5, 6], "relations": [], "dossier": []}}
  ],
  "directions": [
    {"element": "action", "ref": 1, "unit": "not_applicable", "field": "genetic", "direction": 1, "reason": "the cloning advances genetic intervention"},
    {"element": "action", "ref": 2, "unit": "not_applicable", "field": "genetic", "direction": 1, "reason": "the park exploits the products (D5, keeps it going)"},
    {"element": "action", "ref": 3, "unit": "not_applicable", "field": "genetic", "direction": -1, "reason": "argues the making cannot be contained"},
    {"element": "action", "ref": 4, "unit": "not_applicable", "field": "genetic", "direction": 0, "reason": "a theft for a bribe, another end"},
    {"element": "action", "ref": 6, "unit": "not_applicable", "field": "genetic", "direction": 0, "reason": "the acts of a product"},
    {"element": "action", "ref": 7, "unit": "not_applicable", "field": "genetic", "direction": -1, "reason": "halts the park to end its threat"},
    {"element": "participant", "ref": "WU", "unit": "not_applicable", "field": "genetic", "direction": 1, "reason": "the maker"}
  ],
  "fates": [
    {"participant": "NE", "unit": "not_applicable", "ending_action": 6, "fate_earned": "yes", "fate_just": "yes",
     "entries": [{"code": "MV-possession", "conflict": "Nedry's theft"}], "evidence": {"actions": [4, 5, 6], "relations": [], "dossier": []}},
    {"participant": "VI", "unit": "not_applicable", "ending_action": 6, "fate_earned": "no", "fate_just": "no",
     "entries": [], "evidence": {"actions": [5, 6], "relations": [], "dossier": []}}
  ],
  "changes": [],
  "scientists": [
    {"participant": "WU", "unit": "not_applicable", "fields": ["genetic"], "weighs_people_first": "no", "turn_after": "none",
     "expertise": ["scientist"], "description": "Hammond's chief geneticist, who fills the gaps in the dinosaur DNA with frog DNA … [dialogue]",
     "evidence": {"actions": [1], "relations": [], "dossier": []}},
    {"participant": "MA", "unit": "not_applicable", "fields": ["none"], "weighs_people_first": "not_applicable", "turn_after": "none",
     "expertise": ["scientist"], "description": "not_applicable",
     "evidence": {"actions": [3], "relations": [], "dossier": []}}
  ],
  "intervention_outcome": [{"field": "genetic", "value": "negative", "reason": "the cloned dinosaurs kill and the park fails"}],
  "portrayal": [{"unit": "not_applicable", "field": "genetic", "value": "negative", "reason": "the film's lesson is Malcolm's warning: the park's making brings the disaster"}],
  "doubts": [],
  "proposals": []
}
```

Abridged: the full file also holds acts 2, 3, 5, MA, ID, IG, WU, NE, DN and their directions
(`3_judgements.md` §16). The script then gives: tier 1, act 1 condemned `+1` (neg 1), act 2 contested
`+1` (pos 1, neg 1), acts 3 and 7 endorsed `-1` (neg 2): pos 1, neg 4, smaller side a fifth →
`count_check` `negative`, the same as the analyst's portrayal; `what_makes_us` `none`; `identity_stance`
`unmarked`; `scientist_ethics` WU `unmarked`, MA `not_applicable` (no work of the field); practitioners WU `creator` and IG `sponsor`,
both central, aims `benevolent` (contain) and `commercial` (spectacle) → `purpose_valence` `mixed`,
`framing` `ambivalent`, affiliation `corporation`; `nature_nurture` `not_applicable`; `confidence`
`high`. `intervention_outcome` is the analyst's (`negative`).
