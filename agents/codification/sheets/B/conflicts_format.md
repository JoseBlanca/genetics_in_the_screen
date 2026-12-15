# Conflicts format (B)

One file per work: `<imdb_id>.conflicts.json`. No `null`: every field takes a value or its sentinel
(sheet §8). Every reference is an id: participant ids and action `order`s from the fact coding;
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
| `poles` | list of 2 `<pole>`, first pole first | `[]` | `[]` | ✓ | ✓ |
| `violator` | ids | ✓ | `[]` | `[]` | `[]` |
| `victims` | ids | ✓ | ✓ | `[]` | `[]` |
| `acts` | orders | violating acts | the force's harming acts, or `[]` | `[]` | `[]` |
| `answer` | see sheet §8 | `not_applicable` | `not_applicable` | `pole_1` `pole_2` `compromise` `open` `tragic` `no_ending` | `not_applicable` |
| `borne_out` | see sheet §8 | `not_applicable` | `not_applicable` | WK: `pole_1` `pole_2` `both` `neither` `open`; MT: `not_applicable` | G: `pole_1` `pole_2` `open`; H1: `nature` `nurture` `luck` `will` `together` `open` |
| `mode` | `dilemma` `opposition` `implicit` | `not_applicable` | `not_applicable` | ✓ | `not_applicable` |
| `evidence` | `{"actions": [orders], "dossier": [≤1 short quote]}` | ✓ | ✓ | ✓ | ✓ |
| `other` | object, below | ✓ | ✓ | ✓ | ✓ |

`<pole>`: `{"value", "whose", "at_stake", "bearers": [ids], "acts": [orders]}`
(values: sheet §5 and §8; several goods joined by `+`, e.g. `"received_order+cleanliness"`).

`other`, by family (all keys present for the family; sentinels in brackets):

| Family | Keys |
|---|---|
| all | `framing_disputed` [`no`], `authority` [`none`], `legitimacy` [`not_applicable`] |
| MV | `claimed_good` [`none`], `vice` [`not_stated`], `by_omission` [`no`], `outcome`, `torn` [`no`], `whose` (required for MV-welfare, MV-belonging, MV-esteem; else `not_applicable`), `cites` `{"relations": [], "abstract": []}` |
| NV | `source`, `outcome`, `whose` (required: NV harms welfare or belonging), `cites` |
| MT, WK | `remainder` [`not_applicable`], `facets` `{"relation", "beneficiary", "scale"}` [`not_stated`], `pole_cites` `[{"relations": [], "abstract": []}, {…}]` |
| MT-B1 | + `others`, `manner` [`not_applicable`] |
| MT-C1 | + `user_relation` [`not_stated`] |
| MT-E3 | + `position` |
| AC | `pole_cites` |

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
      "other": {"framing_disputed": "no", "authority": "none", "legitimacy": "not_applicable",
                "remainder": "yes",
                "facets": {"relation": "maker and critic", "beneficiary": "InGen", "scale": "an island"},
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
      "other": {"framing_disputed": "no", "authority": "none", "legitimacy": "not_applicable",
                "claimed_good": "none", "vice": "theft", "by_omission": "no", "outcome": "defeated",
                "torn": "no", "whose": "not_applicable",
                "cites": {"relations": ["NE works_under HA"], "abstract": []}}
    }
  ],
  "doubts": ["example abridged: the MV-welfare entry (profit before safety) is left out here"]
}
```
