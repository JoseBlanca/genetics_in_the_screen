# Conflicts format (B)

One file per work: `<imdb_id>.conflicts.json`. No `null`: every field takes a value or its sentinel
(sheet §7). Every reference is an id: participant ids and action `order`s from the fact coding;
relations written `"A relation B"` with the fact coding's ids and relation name.

## Shape

```
{
  "imdb_id": "tt…",
  "entries": [ <entry>, … ],          // [] when nothing passes the key (or anthology)
  "doubts": [ "one line each", … ]    // [] when none
}
```

`<entry>`, every field always present:

| Field | Type | MV | NV | MT, WK | AC |
|---|---|---|---|---|---|
| `code` | string | `MV-<good>` | `NV` | `MT-A1` … `MT-E3`, `WK` | `AC-G1`, `AC-G2`, `AC-H1` |
| `conflict` | string | short label | label | label | label |
| `unit` | string | unit label or `not_applicable` | same | same | same |
| `centrality` | `central` \| `secondary` | ✓ | ✓ | ✓ | ✓ |
| `poles` | list of 2 `<pole>`, first pole first (AC-H1 claim nothing contests: pole 2 `{"value": "not_applicable", "whose": "not_applicable", "at_stake": "not_applicable", "bearers": [], "acts": []}`) | `[]` | `[]` | ✓ | ✓ |
| `violator` | ids | ✓ | `[]` | `[]` | `[]` |
| `victims` | ids | ✓ | ✓ | `[]` | `[]` |
| `acts` | orders | violating acts | the force's harming acts, or `[]` | `[]` | `[]` |
| `answer` | see sheet §7 | `not_applicable` | `not_applicable` | `pole_1` `pole_2` `compromise` `open` `tragic` `no_ending` | `not_applicable` |
| `borne_out` | see sheet §7 | `not_applicable` | `not_applicable` | WK: `pole_1` `pole_2` `both` `neither` `open`; MT: `not_applicable` | G: `pole_1` `pole_2` `open`; H1: `nature` `nurture` `luck` `will` `together` `not_nature` `open` |
| `mode` | `dilemma` `opposition` `implicit` | `not_applicable` | `not_applicable` | ✓ | `not_applicable` |
| `evidence` | `{"actions": [orders], "dossier": [≤1 short quote]}` | ✓ | ✓ | ✓ | ✓ |
| `other` | object, below | ✓ | ✓ | ✓ | ✓ |

`<pole>`: `{"value", "whose", "at_stake", "bearers": [ids], "acts": [orders]}`
(values: sheet §5 and §7; several goods joined by `+`, e.g. `"received_order+cleanliness"`).

`other`, by family (all keys present for the family; sentinels in brackets):

| Family | Keys |
|---|---|
| all | `framing_disputed` [`no`] |
| MV | `claimed_good` [`none` for plain cruelty, or money or power for its own sake; revenge → `esteem`; `not_stated` only when the work never shows the motive] (sheet §7), `vice` [`not_stated`], `by_omission` [`no`], `outcome` (`defeated` `prevails` `unpunished` `redeemed` `no_ending` `mixed`), `outcomes` (`{"<violator id>": outcome, …}` when `mixed`; `not_stated` for a violator whose fate is not given) [`{}`], `torn` [`no`], `cites` `{"relations": [], "abstract": []}` |
| NV | `source`, `outcome`, `cites` |
| MT, WK | `remainder` [`not_applicable`], `pole_cites` `[{"relations": [], "abstract": []}, {…}]` |
| MT-B1 | + `others`, `manner` [`not_applicable`] |
| MT-C1 | + `user_relation` [`not_stated`] |
| MT-E3 | + `position` |
| AC | `pole_cites`; AC-G1 + `situation` (`made` `lost`); AC-G2 + `situation` (`copy` `changed`) |

## Example (abridged *Jurassic Park*; ids from a fact coding: HA Hammond, WU Wu, MA Malcolm, NE Nedry, BS Biosyn, DN dinosaurs, EM embryos, VI visitors)

```json
{
  "imdb_id": "tt0107290",
  "entries": [
    {
      "code": "MT-A1",
      "conflict": "resurrecting dinosaurs",
      "unit": "not_applicable",
      "centrality": "central",
      "poles": [
        {"value": "received_order", "whose": "nature", "at_stake": "extinct life left extinct",
         "bearers": ["MA"], "acts": [3, 9]},
        {"value": "possession+esteem", "whose": "own", "at_stake": "the park, Hammond's dream",
         "bearers": ["HA", "WU"], "acts": [1, 2]}
      ],
      "violator": [], "victims": [], "acts": [],
      "answer": "pole_1",
      "borne_out": "not_applicable",
      "mode": "opposition",
      "evidence": {"actions": [1, 2, 3, 9, 12], "dossier": []},
      "other": {"framing_disputed": "no", "remainder": "yes",
                "pole_cites": [{"relations": [], "abstract": ["ID1"]}, {"relations": [], "abstract": []}]}
    },
    {
      "code": "MV-possession",
      "conflict": "Nedry steals the embryos",
      "unit": "not_applicable",
      "centrality": "secondary",
      "poles": [],
      "violator": ["NE"], "victims": ["HA"], "acts": [6],
      "answer": "not_applicable",
      "borne_out": "not_applicable",
      "mode": "not_applicable",
      "evidence": {"actions": [6, 7], "dossier": []},
      "other": {"framing_disputed": "no",
                "claimed_good": "none", "vice": "theft", "by_omission": "no", "outcome": "defeated",
                "outcomes": {}, "torn": "no",
                "cites": {"relations": ["NE works_under HA"], "abstract": []}}
    }
  ],
  "doubts": ["example abridged: the MV-welfare entry (profit before safety) is left out here"]
}
```
