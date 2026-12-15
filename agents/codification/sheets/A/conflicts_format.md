# Conflicts output format (A)

One file per work: `<imdb_id>.conflicts.json`. No `null` anywhere: use `none`, `not_stated`,
`not_applicable`, or `[]` for an empty list. Every reference is an id: participant ids and action
`order` numbers from the fact coding. What each value means: `conflicts.md` §7.

## Shape

```
{
  "imdb_id": "tt…",
  "entries": [ <entry>, … ],          // [] when no conflict passes the thresholds, or anthology
  "doubts": [ "one line each", … ]    // [] when none
}
```

### Entry

| Field | MV | NV | MT | WK | AC |
|---|---|---|---|---|---|
| `code` | `MV-<good>` | `NV` | `MT-A1` … `MT-E3` | `WK` | `AC-G1` · `AC-G2` · `AC-H1` |
| `conflict` | short label, always; distinct for two entries with one code | ← | ← | ← | ← |
| `unit` | unit label, or `not_applicable` | ← | ← | ← | ← |
| `centrality` | `central` · `secondary` (`conflicts.md` P8) | ← | ← | ← | ← |
| `poles` | `[]` | `[]` | two | two | two |
| `violator` | ids (makers of a made threat) | `[]` | `[]` | `[]` | `[]` |
| `victims` | ids | ids | `[]` | `[]` | `[]` |
| `acts` | orders of the violation | orders of the harm; `[]` when the fact coding has no harming act (the dossier quote then shows the harm) | `[]` | `[]` | `[]` |
| `answer` | `not_applicable` | `not_applicable` | `pole_1` · `pole_2` · `compromise` · `open` · `tragic` · `no_ending` | as MT | `not_applicable` |
| `borne_out` | `not_applicable` | `not_applicable` | `not_applicable` | `pole_1` · `pole_2` · `both` · `neither` · `open` | G1, G2: `pole_1` · `pole_2` · `open`; H1: `nature` · `nurture` · `luck` · `will` · `together` · `open` |
| `mode` | `not_applicable` | `not_applicable` | `dilemma` · `opposition` · `implicit` | as MT | `not_applicable` |
| `evidence` | `{"actions": [orders], "dossier": [≤ 1 short quote]}`; `dossier: []` when the facts suffice | ← | ← | ← | ← |
| `other` | see below | | | | |

### Pole (MT, WK, AC; pole 1 first, as in `conflicts.md` §5)

| Field | Values |
|---|---|
| `value` | MT: a good (`welfare` · `freedom` · `dignity` · `possession` · `belonging` · `security` · `received_order` · `cleanliness` · `knowledge` · `esteem` · `integrity`), several joined by `+` in that order (`received_order+cleanliness`); MT-E3: `punish` · `help`; WK: `evidence` · `rigour` · `orthodoxy` · `faith` · `intuition` · `heterodoxy`; AC-G1: `thing` · `person`; AC-G2: `body` · `mind`; AC-H1: `nature` · `nurture` · `luck` · `will` · `nature+nurture` (both set against the will) |
| `whose` | which values for which pole: `conflicts.md` §5. Full list: `self` · `kin` · `partner` · `group` (the agent's own people) · `community` (a group the agent lives among) · `strangers` · `one_person` · `many` · `future_people` · `made_being` · `a_people` · `humankind` · `science` · `user` · `users_people` · `others` · `nature` · `god` · `tradition` (holders of the received order) · `not_stated`; `not_applicable` for MT-E3, WK, AC |
| `at_stake` | a few words: what is risked or kept ("his parentage" · "the dead's rest") |
| `bearers` | participant ids who act or argue for the pole; `[]` if none (implicit) |
| `acts` | action orders for the pole; `[]` if none |

### `other` (every key of the family present; sentinel when it does not apply)

| Key | Families | Values |
|---|---|---|
| `framing_disputed` | all | `yes` (the work stages the dispute) · `no` |
| `authority` | all | who holds an authority in the conflict: `state` · `church` · `parent` · `doctor` · `employer` · `maker` · `scientific_establishment` · `none` |
| `legitimacy` | all | from the work's view: `granted` · `denied` · `disputed` · `not_applicable` (when `authority: none`) |
| `cited` | all | relations (`"A relation B"`) and abstract participant ids (ideas, practices, knowledge) cited: `{"pole_1": [...], "pole_2": [...]}` (MT, WK, AC) or `{"violation": [...]}` (MV, NV); `[]` when none |
| `claimed_good` | MV | a good, or `none` |
| `vice` | MV | from `conflicts_appendix_MV_NV.md`, or `none` |
| `by_omission` | MV | `yes` (a failure to act) · `no` |
| `torn` | MV | `yes` · `no` |
| `outcome` | MV | `defeated` · `prevails` · `redeemed` · `no_ending` |
| `outcome` | NV | `overcome` · `survived_at_cost` · `lost` · `no_ending` |
| `source` | NV | `natural` · `unknown` (no agent known) |
| `whose` | MV, NV | whose good was harmed (pole `whose` list) |
| `remainder` | MT, WK | `yes` · `no` (answer `pole_1`/`pole_2`); `not_applicable` otherwise |
| `facets` | MT, WK | `{"relation": "...", "beneficiary": "...", "scale": "..."}`: the relation between the bearers, who benefits, the scale; each a few words |
| `others`, `manner` | MT-B1 | `community` · `strangers`; `brother` · `included` · `tolerated` · `attacked` · `not_applicable` (outsiders not a group) |
| `user_relation` | MT-C1 | `maker_owner` · `scientist` · `other` · `not_stated` |
| `position` | MT-E3 | `wronged` · `on_behalf` · `wrongdoer` |
| `situation` | AC | AC-G1: `made` · `lost`; AC-G2: `copy` · `changed`; AC-H1: `not_applicable` |

Every order in `poles[].acts` or `acts` also appears in `evidence.actions`.

### Defaults: when the dossier does not show it, write the sentinel; do not infer

| Field | Default |
|---|---|
| `whose`, `facets` parts, `user_relation` | `not_stated` |
| `authority` · `legitimacy` | `none` · `not_applicable` |
| `framing_disputed`, `torn`, `by_omission` | `no` |
| `claimed_good`, `vice` | `none` |
| `cited`, `bearers`, pole `acts`, `evidence.dossier` | `[]` |
| `outcome` (MV, NV), `answer` | `no_ending` when the dossier gives no ending |

## Example (illustrative; ids and orders invented)

Facts: HA Hammond (protagonist), WU Wu, MA Malcolm, NE Nedry, BS Biosyn, DN dinosaurs, VI
visitors; 1 WU `create` DN (purpose `mastery`, motive `wealth`); 3 MA `argue` against the park;
4 NE `free` DN to steal embryos for BS; 5 DN `damage` VI.

```json
{
  "imdb_id": "tt0107290",
  "entries": [
    {
      "code": "MT-A1", "conflict": "the park's making", "unit": "not_applicable",
      "centrality": "central",
      "poles": [
        {"value": "received_order", "whose": "nature", "at_stake": "life left extinct",
         "bearers": ["MA"], "acts": [3]},
        {"value": "possession+esteem", "whose": "self", "at_stake": "the park and its fame",
         "bearers": ["HA", "WU"], "acts": [1]}
      ],
      "violator": [], "victims": [], "acts": [],
      "answer": "pole_1", "borne_out": "not_applicable", "mode": "opposition",
      "evidence": {"actions": [1, 3, 5], "dossier": []},
      "other": {"framing_disputed": "no", "authority": "none", "legitimacy": "not_applicable",
                "cited": {"pole_1": [], "pole_2": []}, "remainder": "yes",
                "facets": {"relation": "maker and sceptic", "beneficiary": "the company",
                           "scale": "an island"}}
    },
    {
      "code": "MV-possession", "conflict": "Nedry's theft", "unit": "not_applicable",
      "centrality": "secondary", "poles": [],
      "violator": ["NE"], "victims": ["HA"], "acts": [4],
      "answer": "not_applicable", "borne_out": "not_applicable", "mode": "not_applicable",
      "evidence": {"actions": [4], "dossier": []},
      "other": {"framing_disputed": "no", "authority": "none", "legitimacy": "not_applicable",
                "cited": {"violation": []}, "claimed_good": "none", "vice": "theft",
                "by_omission": "no", "torn": "no", "outcome": "defeated", "whose": "one_person"}
    }
  ],
  "doubts": ["MV-welfare (profit before safety) considered, not coded: the work grants the park some weight"]
}
```
