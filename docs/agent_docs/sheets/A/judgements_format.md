# Judgements output format (A)

One file per work: `<imdb_id>.judgements.json`. No `null` anywhere: use `none`, `not_stated`,
`not_applicable`, or `[]` for an empty list. Every reference is an id: participant ids and action
`order` numbers from the fact coding, relations as `"A relation B"` (as in the conflict entries'
`other.cited`), entries as `{"code", "conflict"}` with the entry's own `conflict` label. What each
value means: `judgements.md`. Traces as in the sheet (J = `3_judgements.md`, F =
`1_foundations.md`, 6 = `6_tensions_and_violations.md`, D = `2_facts.md`, R = `docs/rulings.md`).

The coder records only the fields below. The portrayal, the stances and the site's fields are
**script-derived** (§4) into `<imdb_id>.derived.json`; the coder never writes them.

## 1. Shape (all coder-recorded)

```
{
  "imdb_id": "tt…",
  "units": [ {"label": "…", "kind": "arc" | "episode"}, … ],   // [] unless coded in units (labels as in the facts)
  "judgements": [ <judgement>, … ],     // [] only for an anthology
  "fates": [ <fate>, … ],
  "scientists": [ <scientist>, … ],     // every participant with expertise scientist or clinician; [] if none
  "aims": [ <aim>, … ],                 // only practitioners whose aims span several classes; usually []
  "intervention_outcome": {"value": "positive" | "negative" | "mixed" | "neutral" | "not_applicable", "reason": "one line"},
  "portrayal": [ <reading>, … ],        // the coder's judgement: one per unit, plus one with unit "not_applicable" for the whole entry
  "doubts": [ "one line each", … ]
}
```

### Judgement (one per judged element; an element not listed is `not_judged`)

| Field | Values |
|---|---|
| `element` | `action` · `participant` · `relation` |
| `ref` | action `order` (integer) · participant id · `"A relation B"` |
| `unit` | unit label, or `not_applicable` |
| `minimum_set` | `yes` · `no` (`judgements.md` §6.2) |
| `value` | `endorsed` · `condemned` · `contested` · `unmarked` (the starting value when it changes) |
| `source` | `carried` · `overridden` · `judged` |
| `entries` | carried, overridden: the entries that carry the value; judged: `[]`, or the clashing entries (§9.6 of J); each `{"code": "MT-A1", "conflict": "<label>"}` |
| `carried_value` | overridden: the value the entry carried; otherwise `not_applicable` |
| `reason` | one line; required for `overridden` and for a clash (name both entries); otherwise a short line or `none` |
| `evidence` | `{"actions": [orders], "relations": ["A relation B"], "dossier": [≤ 1 short quote]}`; all `[]` for `carried`; overridden and judged cite at least one action or relation |
| `direction` | `"+1"` · `"-1"` · `"0"` for actions, abstract participants and practitioners; `"not_applicable"` for relations and other participants |
| `direction_reason` | one line (also for `"0"`); `none` with `not_applicable` |
| `changes` | participants only: `[{"value": …, "after": <order>, "because_of": [orders and/or "development"] or ["not_stated"]}]`; `[]` when none or not a participant |

### Fate (each participant whose story ends with a significant outcome)

| Field | Values |
|---|---|
| `participant`, `unit` | id; unit label or `not_applicable` |
| `ending_action` | the `order` of the action that ends its story |
| `fate_earned`, `fate_just` | `yes` · `no` · `unmarked` |
| `entries` | entries used as evidence (an MV's `outcome`, MT-E3's answer), or `[]` |
| `evidence` | as for judgements |

### Scientist (every participant with `expertise` `scientist` or `clinician`)

| Field | Values |
|---|---|
| `participant`, `unit` | id; unit label or `not_applicable` |
| `weighs_people_first` | `yes` · `no` · `not_shown` (default `not_shown`) |
| `repents_after` | `order` of the act of repentance after a violation (regret in words or acts), or `none` |
| `description` | three to six sentences, with source labels (sheet §10); `not_applicable` for a scientist who does no genetic work |
| `evidence` | as for judgements; all `[]` when both values are defaults |

### Aim (only a practitioner whose genetic acts fall in more than one `research_purpose` class, §4 D9)

| Field | Values |
|---|---|
| `practitioner`, `unit` | id; unit label or `not_applicable` |
| `main_aim` | a `research_purpose` value (§4 D9), or `both` (both carry real weight) |
| `reason` | one line |

### Reading

`{"unit": "<label>" | "not_applicable", "value": "positive" | "negative" | "mixed" | "neutral",
"reason": "one sentence"}`

### Defaults

| Field | Default |
|---|---|
| `minimum_set` | `no` |
| `carried_value` | `not_applicable` |
| `reason`, `direction_reason` | `none` (except where required) |
| `entries`, `changes`, `evidence.*`, `units`, `aims` | `[]` |
| `weighs_people_first` | `not_shown` |
| `repents_after` | `none` |

Checks a validator runs: every carried or overridden judgement names an entry that exists in the
work's conflicts file and cites the element; every order and id exists in the facts; every
minimum-set element of `judgements.md` §6.2 that a script can find (protagonists, antagonists,
their harming acts) is present.

## 2. Coder-recorded and script-derived

| Value | Who | Source |
|---|---|---|
| element judgements, `source`, overrides, `entries`, evidence | coder | J §8–§11 |
| `fate_earned`, `fate_just` | coder | J §12 |
| changes of a participant's judgement | coder | J §13 |
| `direction` and its reason | coder | J §14.1–14.4 |
| `weighs_people_first` (step 3 of `scientist_ethics`), `repents_after` | coder | J §15.3 |
| `main_aim` | coder | J §15.4 (`purpose_valence`: "the main one … decides; mixed only when both carry real weight") |
| `intervention_outcome` | coder | J §15.4; R trial 2 |
| `portrayal` (`science_valence` = `overall_portrayal`), with reason | coder | J §14.6 |
| contributions, tiers, threshold: the count (`count_check`), a check only | script | J §14.5 |
| pooling of units | script | F Units |
| `what_makes_us`, `identity_stance`, `scientist_ethics` (and its changes) | script | J §15.1–15.3 |
| practitioners and their fields, nature against nurture, `confidence` | script | J §15.4 |
| lists for the curator | script | J §10, §14.7 |

## 3. What the script reads

This file; the work's `<id>.conflicts.json` (fields: `code`, `conflict`, `unit`, `centrality`,
`poles[].value`, `poles[].bearers`, `poles[].acts`, `violator`, `acts`, `answer`, `borne_out`,
`mode`, `other.torn`, `other.outcome`, `other.outcomes`, `other.situation`); the work's
`<id>.facts.json` (participants: `abstract`, `expertise`, `affiliation`; actions: `order`, `unit`,
`agents`, `instigator`, `act`, `patients[].role`, `patients[].outcomes[].valence`, `purpose`,
`motive`, `caused_by`, the fields that make an action genetic, D §2.4; participants' `origin`;
`coding_basis`); and the entry's scope groups (`0_scope.md`).

## 4. Derivation rules (script)

| # | Derives | Rule | Source |
|---|---|---|---|
| D1 | contribution of a judged element | only elements with `direction` `"+1"` or `"-1"`: `endorsed` → +d on its side; `condemned` → −d; `unmarked` → nothing; `contested` → weight 1 on **each** side, nothing to the sum | J §14.5; R rubric integration 1 |
| D2 | tier | 1: actions; 2: participants that are abstract (`abstract` in the facts: knowledge, idea, practice); 3: other participants with a numeric direction (makers, sponsors, other practitioners); relations: none | J §14.5 |
| D3 | tier result | per tier: P = Σ positive weights, N = Σ negative weights (contested counted on both), sum = P − N. The deciding tier is the first of 1, 2, 3 with P + N > 0. In it: min(P, N) ≥ (P + N)/3 → `mixed`; else sum > 0 → `positive`, sum < 0 → `negative`. No deciding tier → `neutral`. No minimum weight before a tier decides | J §14.5; R stage 1; R stage 2 (no minimum weight) |
| D4 | `count_check`; `science_valence`, `overall_portrayal` | `count_check` = D3 over the unit's judgements; `science_valence` = `overall_portrayal` = the coder's `portrayal` (per unit and whole entry) | J §14.5, §14.6 |
| D5 | series coded in units | D1–D4 per unit. The entry: each `arc` one vote; all `episode` units pooled into one vote by this same rule. Set aside `neutral` and `mixed` votes; among `positive` and `negative`, `mixed` when the smaller side has ≥ 1/3 of them, else the larger; with none, `mixed` if any vote is `mixed`, else `neutral` | F Units; J §15.4 (Series) |
| D6 | `what_makes_us` | the unit's AC-H1 entries: none → `none`; all with one `borne_out` → it; differing → the central entry's; more than one central and differing → `open`. Values `nature` · `nurture` · `luck` · `will` · `together` · `open` · `none` | J §15.1; R last two points 2 |
| D7 | `identity_stance` | the unit's AC-G1 and AC-G2 entries with `other.situation` `made` or `copy` only. Each entry's direction: the `value` of the pole it bears out: `person` (G1) or `mind` (G2) → person; `thing` (G1) or `body` (G2) → origin. None → `unmarked`; any such entry with `borne_out: open` → `contested`; all one direction → `person_defines` or `origin_defines`; opposite directions: one central → its direction; more than one central → `contested` | J §15.2; R judgements §17 3–10; R trial 1 d21 (AC-G2 body first) |
| D8 | `scientist_ethics` (per `scientists` row; only those who do genetic work, else `not_applicable`) | signals from the unit's entries: **conflicted**: an MT entry with `mode: dilemma` and the scientist among the bearers of both poles, or an MV with the scientist in `violator` and `torn: yes`; **indifferent**: an MV with the scientist in `violator` and `torn: no`. Only conflicted → `conflicted`. Only indifferent → `indifferent`, and if `repents_after` ≠ `none`, a change to `conflicted` `after` it (`because_of` [it]). Both: `repents_after` ≠ `none` → as the previous case; else the central entries' signal; a tie → `conflicted`. Neither: `weighs_people_first: yes` → `scrupulous`, else `unmarked` | J §15.3; R judgements §17 3–10 (torn → conflicted) |
| D9 | practitioners | any participant that is an agent or instigator of a genetic action (D §2.4). **Central**: its genetic acts are cited in a central entry (pole `acts` or MV `acts`) or have `minimum_set: yes`. For each central practitioner: | J §15.4 |
| | `role` | agent of `create` or `modify` → `creator`; agent of a genetic `use`, `free`, `damage` or `care` → `deployer`; both → `creator_and_deployer`; instigator only → `sponsor` | J §15.4 |
| | `research_purpose` | classes from the purposes and motives of its genetic acts: `heal`, `protect`, `relieve`, `contain`, motive `compassion` → `benevolent`; `weapon` with affiliation `military` → `military`, otherwise → `malevolent`; motive `cruelty` → `malevolent`; `punish`, motive `redress` → `revenge`; motive `wealth`, `spectacle`, `spare_parts`, `food`, `labour`, `material` → `commercial`; `control`, motive `power`, `mastery` → `power`; `know`, motives `curiosity`, `ambition` → `curiosity`; `bond`, `reproduce`, `replicate`, motive `love` → `personal`; `shape_heredity`, motive `belief` → `ideological`; none → `not_stated`. One class → it; several → the coder's `main_aim` (`both` → all classes listed) | J §15.4 |
| | `purpose_valence` | `benevolent` → `positive`; `commercial` alone → `negative`, with `benevolent` → `mixed`; `malevolent`, `power` → `negative`; `curiosity`, `personal` → `neutral`; `military`, `revenge`, `ideological` → by the judgement of its genetic acts (`endorsed` → `positive`, `condemned` → `negative`, `contested` → `mixed`); `not_stated` → `not_applicable`; `main_aim: both` → `mixed` | J §15.4; R rubric integration 2 |
| | `framing` | the practitioner's judgement `value`: `endorsed` → `hero`; `condemned` → `villain`; `contested` → `ambivalent`; `unmarked` → `neutral` | J §15.4 |
| | `affiliation` | facts `affiliation`: `civil_government` → `government`; `medical_institution` → `medical`; `independent`, `not_applicable` → `independent`; `family`, `community` → `other`; the rest by name | J §15.4 |
| | `rationale` | the entries and the evidence of the judgements it is derived from | J §15.4 |
| D10 | `intervention_outcome` | recorded by the coder (sheet E2b), not derived | J §15.4 |
| D11 | nature against nurture | only entries in the scope group `nature_nurture`: `what_makes_us` `nature` → `nature`; `nurture` → `nurture`; `luck` → `luck`; `will` → `will`; `together` → `both`; `none`, `open` → `not_applicable` | J §15.4; R rubric integration 3 |
| D12 | `confidence` | `coding_basis` `complete` → `high`; `anthology`, `minor` → `medium`; `thin` → `low` | J §15.4 |
| D13 | lists for the curator | every `overridden` judgement; every clash (`judged` with entries); every unit or work where `count_check` ≠ the coder's `portrayal`; every case flagged below | J §9.6, §10, §14.7 |

**Cases the sources do not settle** (the script writes `flagged` and lists them for the curator,
`notes.md`): AC-H1 entries that differ with none central (D6); AC-G1/G2 opposite with none central
(D7); an MV `redeemed` for a scientist with `repents_after: none` (D8); a central practitioner
not judged (D9 `framing`), or more than five central practitioners; several classes and no
`main_aim` (D9); `military`, `revenge` or `ideological` acts judged `unmarked` or differently from
each other (D9); pooling of the stances across units (D5 covers the portrayal only).

## 5. Example (illustrative; facts as in `2_facts.md` §7, entries as in `conflicts_format.md`)

Entries: MT-A1 "the park's making" (answer `pole_1`; pole 1 bearers MA, ID, acts 3, 7; pole 2
bearers HA, IG, WU, acts 1, 2); MV-possession "Nedry's theft" (violator NE, act 4, `defeated`).
Shortened: the other judgements are in `judgements_appendix_readings.md` §C.

```json
{
  "imdb_id": "tt0107290",
  "units": [],
  "judgements": [
    {"element": "action", "ref": 1, "unit": "not_applicable", "minimum_set": "no",
     "value": "condemned", "source": "overridden",
     "entries": [{"code": "MT-A1", "conflict": "the park's making"}],
     "carried_value": "contested",
     "reason": "the work condemns the act itself: it brings the deaths (acts 5-6), for spectacle and profit, against the warning of act 3",
     "evidence": {"actions": [1, 3, 5, 6], "relations": [], "dossier": []},
     "direction": "+1", "direction_reason": "the cloning advances genetic intervention",
     "changes": []},
    {"element": "action", "ref": 7, "unit": "not_applicable", "minimum_set": "no",
     "value": "endorsed", "source": "carried",
     "entries": [{"code": "MT-A1", "conflict": "the park's making"}],
     "carried_value": "not_applicable", "reason": "none",
     "evidence": {"actions": [], "relations": [], "dossier": []},
     "direction": "-1", "direction_reason": "halting the park ends the practice, and that is what it is done for",
     "changes": []},
    {"element": "participant", "ref": "HA", "unit": "not_applicable", "minimum_set": "yes",
     "value": "contested", "source": "carried",
     "entries": [{"code": "MT-A1", "conflict": "the park's making"}],
     "carried_value": "not_applicable", "reason": "none",
     "evidence": {"actions": [], "relations": [], "dossier": []},
     "direction": "+1", "direction_reason": "the sponsor of the cloning",
     "changes": []},
    {"element": "action", "ref": 6, "unit": "not_applicable", "minimum_set": "yes",
     "value": "unmarked", "source": "judged", "entries": [],
     "carried_value": "not_applicable",
     "reason": "an instinctive attack; the work judges the acts that led to it",
     "evidence": {"actions": [5, 6], "relations": [], "dossier": []},
     "direction": "0", "direction_reason": "the acts of a product",
     "changes": []}
  ],
  "fates": [
    {"participant": "NE", "unit": "not_applicable", "ending_action": 6,
     "fate_earned": "yes", "fate_just": "yes",
     "entries": [{"code": "MV-possession", "conflict": "Nedry's theft"}],
     "evidence": {"actions": [4, 5, 6], "relations": [], "dossier": []}}
  ],
  "scientists": [
    {"participant": "WU", "unit": "not_applicable", "weighs_people_first": "no",
     "repents_after": "none", "evidence": {"actions": [], "relations": [], "dossier": []}}
  ],
  "aims": [],
  "intervention_outcome": {"value": "negative", "reason": "the cloned dinosaurs kill and the park fails"},
  "portrayal": [
    {"unit": "not_applicable", "value": "negative", "reason": "the film's lesson is Malcolm's warning"}
  ],
  "doubts": []
}
```

The script then gives (D1–D4): tier 1 holds act 1 (−1), act 3 (−1), act 7 (−1) and act 2
(contested, 1 on each side): P = 1, N = 4, the smaller side a fifth → `negative`;
`what_makes_us: none`; `identity_stance: unmarked`; Wu `unmarked`.
