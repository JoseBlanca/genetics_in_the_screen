# Facts output format

One file per work: `<imdb_id>.facts.json`. No `null` anywhere: `none`, `not_stated`,
`not_applicable`, or `[]` for an empty list; every slot takes these sentinels, even where its list
does not show them. A slot marked "several" is always a list, even with one
value. Every reference is an id: participant ids (short capitals: `WU`), action `order` numbers.
What each value means: `facts.md`.

## Shape

| Field | Content |
|---|---|
| `imdb_id`, `title`, `coder` | strings |
| `central_conflict` | one sentence, written first, never revised (`facts.md` §2) |
| `units` | `[]`, or one `{"label", "kind": "arc"·"episode", "central_conflict"}` per unit |
| `participants` | concrete or abstract (below) |
| `actions` | in story-world order; `order` unique in the work |
| `relations` | `{"a", "relation", "b", "known_at_start", "revealed_late", "changes", "evidence"}` |
| `context` | the facets of `facts.md` §7 |
| `coding_basis` | `complete` · `thin` · `anthology` · `minor` |
| `amendments` | `[]` or `{"field": "plot"·"genetics_summary", "problem", "quote", "replacement"}` |
| `proposals` | `[]` or `{"slot", "term", "definition", "why"}` |
| `doubts` | `[]` or `{"where", "chosen", "alternative", "why"}` |

### Concrete participant

`id`, `name`, `units` (unit labels; `["not_applicable"]` outside units), `kind` (list), `hybrid`,
`collectivity`, `origin`, `genetic_status` (list), `variant_origin`, `knows_origin`, `mind`,
`life_stage`, `sex`, `gender`, `expertise` (list), `affiliation`, `narrative_role`
(a value; in units a list of `{"unit", "value"}`), `attitude_to_own_work`, `life_outside_work`,
`method`, `manner`, `practical_sense`, `warmth`, `fixation`, `mental_state`, `trait_basis`
(`{}` or `{"<trait>": "plot"·"label"}` for each filled portrayal trait), `changes` (list of
`{"trait", "value", "after", "because_of"}`), `story_end` (list of `{"action", "fate"}`; `[]`),
`evidence` (list of quotes for traits not obvious from the actions; labels with their source tag).

### Abstract participant

`id`, `name`, `units`, `abstract` (`knowledge` · `idea` · `practice`); ideas add `claim`,
`polarity`, `borne_out`, `decided_by` (list), `built_to_test` (`yes` · `no`).

### Action

`order`, `unit`, `caused_by` (list), `backstory`, `agents` (list), `agency`, `act`, `stance`,
`technique` (list), `trait` (list), `by_heredity`, `by_omission`, `defies` (list), `expression`,
`experimental`, `patients` (list of `{"id", "role", "consent", "outcomes"}`; each outcome
`{"domain", "valence", "foresight"}` plus `"after"` when later than the act; `[]` when none),
`purpose` (list), `motive` (list), `success`, `instigator` (list of ids, or `["none"]`),
`beneficiary` (list of ids, or `["none"]` / `["not_stated"]`), `revealed_late`, `evidence` (the
sentence), `evidence_extra` (list of `{"slot", "quote"}`; `[]`).

### Context

`based_on_real_events`, `time`, `regime`, `access` (a value, or per society a list
of `{"society": "<id>", "value"}`), `realism`, `register` (list), `social_axis` (list).

### Defaults: when the dossier does not show it, write the sentinel; do not infer

You may **leave out any slot whose value is its default** below: `code/validate_coding.py` writes it
in and lists what it filled, so the stored file is complete and has no `null`. Never leave out
`consent` or `foresight` where they apply (write `not_stated` if the dossier is silent), nor ids,
`order`, `act`, `agents`, `patients`, `evidence`, `central_conflict`. Write a slot whenever its value
is a choice, even if it equals the default.

Check and fill with `uv run code/validate_coding.py facts <your folder> --fill`; fix every error it
reports and run it again until it reports none.

| Field | Default |
|---|---|
| `motive`, `purpose`, `beneficiary`, traits that apply | `not_stated` |
| `foresight`, `consent` where they apply | always written (`not_stated` when not said) |
| `story_end` of a concrete participant | always written (`[]` when the ending is not significant or not stated) |
| scientist traits for non-scientists; portrayal traits for things, groups, beings without a person's mind; `stance`, `expression` where they do not apply | `not_applicable` |
| `defies` | `["none"]` |
| `by_heredity`, `by_omission`, `experimental`, `backstory`, `revealed_late` | `no` |
| `instigator` | `["none"]` |
| `caused_by`, `changes`, `evidence_extra`, `units` (work not in units) | `[]` |
| `unit` (work not in units) | `not_applicable` |

## Example (abridged *Jurassic Park*; see `facts_appendix_examples.md` for the full coding)

```json
{
  "imdb_id": "tt0107290",
  "title": "Jurassic Park",
  "coder": "A1",
  "central_conflict": "A businessman's park of cloned dinosaurs escapes his control and kills, as a scientist warned it would.",
  "units": [],
  "participants": [
    {"id": "WU", "name": "Henry Wu", "units": ["not_applicable"], "kind": ["human"], "hybrid": "no",
     "collectivity": "single", "origin": "natural", "genetic_status": ["none"],
     "variant_origin": "not_applicable", "knows_origin": "not_applicable", "mind": "person",
     "life_stage": "adult", "sex": "male", "gender": "not_applicable", "expertise": ["scientist"],
     "affiliation": "corporation", "narrative_role": "supporting",
     "attitude_to_own_work": "committed", "life_outside_work": "not_stated", "method": "not_stated",
     "manner": "not_stated", "practical_sense": "not_stated", "warmth": "not_stated",
     "fixation": "not_stated", "mental_state": "not_stated", "trait_basis": {},
     "changes": [], "story_end": [], "evidence": []},
    {"id": "NE", "name": "Dennis Nedry", "units": ["not_applicable"], "kind": ["human"], "hybrid": "no",
     "collectivity": "single", "origin": "natural", "genetic_status": ["none"],
     "variant_origin": "not_applicable", "knows_origin": "not_applicable", "mind": "person",
     "life_stage": "adult", "sex": "male", "gender": "not_applicable", "expertise": ["engineer"],
     "affiliation": "corporation", "narrative_role": "antagonist",
     "attitude_to_own_work": "not_applicable", "life_outside_work": "not_applicable",
     "method": "not_applicable", "manner": "not_stated", "practical_sense": "not_stated",
     "warmth": "not_stated", "fixation": "not_stated", "mental_state": "not_stated",
     "trait_basis": {}, "changes": [], "story_end": [{"action": 3, "fate": "death"}], "evidence": []},
    {"id": "DN", "name": "the dinosaurs", "units": ["not_applicable"], "kind": ["animal"], "hybrid": "yes",
     "collectivity": "population", "origin": "cloned", "genetic_status": ["clone"],
     "variant_origin": "not_applicable", "knows_origin": "not_applicable", "mind": "sentient",
     "life_stage": "mixed", "sex": "female", "gender": "not_applicable", "expertise": ["not_applicable"],
     "affiliation": "not_applicable", "narrative_role": "antagonist",
     "attitude_to_own_work": "not_applicable", "life_outside_work": "not_applicable",
     "method": "not_applicable", "manner": "not_applicable", "practical_sense": "not_applicable",
     "warmth": "not_applicable", "fixation": "not_applicable", "mental_state": "not_applicable",
     "trait_basis": {}, "changes": [], "story_end": [], "evidence": ["the frog DNA lets them change sex and breed"]},
    {"id": "IG", "name": "InGen", "units": ["not_applicable"], "kind": ["human"], "hybrid": "no",
     "collectivity": "organisation", "origin": "not_applicable", "genetic_status": ["not_applicable"],
     "variant_origin": "not_applicable", "knows_origin": "not_applicable", "mind": "not_applicable",
     "life_stage": "not_applicable", "sex": "not_applicable", "gender": "not_applicable",
     "expertise": ["authority", "scientist"], "affiliation": "corporation",
     "narrative_role": "antagonist", "attitude_to_own_work": "not_applicable",
     "life_outside_work": "not_applicable", "method": "not_applicable", "manner": "not_applicable",
     "practical_sense": "not_applicable", "warmth": "not_applicable", "fixation": "not_applicable",
     "mental_state": "not_applicable", "trait_basis": {}, "changes": [], "story_end": [], "evidence": []},
    {"id": "ID", "name": "life cannot be contained", "units": ["not_applicable"], "abstract": "idea",
     "claim": "natural_order", "polarity": "asserts", "borne_out": "yes",
     "decided_by": ["not_applicable"], "built_to_test": "yes"}
  ],
  "actions": [
    {"order": 1, "unit": "not_applicable", "caused_by": [], "backstory": "yes", "agents": ["WU"],
     "agency": "intentional", "act": "create", "stance": "not_applicable",
     "technique": ["cloning", "engineering"], "trait": ["whole_genome", "sex", "fertility"],
     "by_heredity": "no", "by_omission": "no", "defies": ["none"], "expression": "contrary",
     "experimental": "no",
     "patients": [{"id": "DN", "role": "product", "consent": "not_applicable",
                   "outcomes": [{"domain": "reproduction", "valence": "benefit", "foresight": "unforeseen"}]}],
     "purpose": ["spectacle", "contain"], "motive": ["orders"], "success": "achieved",
     "instigator": ["IG"], "beneficiary": ["IG"], "revealed_late": "no",
     "evidence": "the dossier sentence the action is coded from",
     "evidence_extra": [{"slot": "expression", "quote": "made all female, they breed through the frog DNA"}]},
    {"order": 2, "unit": "not_applicable", "caused_by": [1], "backstory": "no", "agents": ["NE"],
     "agency": "intentional", "act": "free", "stance": "not_applicable",
     "technique": ["not_applicable"], "trait": ["none"], "by_heredity": "no", "by_omission": "no",
     "defies": ["ban"], "expression": "not_applicable", "experimental": "no",
     "patients": [{"id": "DN", "role": "affected", "consent": "not_applicable",
                   "outcomes": [{"domain": "liberty", "valence": "benefit", "foresight": "unforeseen"}]}],
     "purpose": ["evade"], "motive": ["wealth"], "success": "achieved",
     "instigator": ["none"], "beneficiary": ["NE"], "revealed_late": "no",
     "evidence": "the dossier sentence", "evidence_extra": []},
    {"order": 3, "unit": "not_applicable", "caused_by": [2], "backstory": "no", "agents": ["DN"],
     "agency": "instinctive", "act": "damage", "stance": "not_applicable",
     "technique": ["not_applicable"], "trait": ["none"], "by_heredity": "no", "by_omission": "no",
     "defies": ["not_applicable"], "expression": "not_applicable", "experimental": "no",
     "patients": [{"id": "NE", "role": "affected", "consent": "not_applicable",
                   "outcomes": [{"domain": "life", "valence": "harm", "foresight": "not_applicable"}]}],
     "purpose": ["not_applicable"], "motive": ["drive"], "success": "not_applicable",
     "instigator": ["none"], "beneficiary": ["not_applicable"], "revealed_late": "no",
     "evidence": "the dossier sentence", "evidence_extra": []}
  ],
  "relations": [
    {"a": "WU", "relation": "member_of", "b": "IG", "known_at_start": "known", "revealed_late": "no",
     "changes": [], "evidence": "dossier sentence"}
  ],
  "context": {
    "based_on_real_events": "fiction", "time": "contemporary",
    "regime": "exceptional", "access": "not_applicable", "realism": "impossible",
    "register": ["dramatic"], "social_axis": ["none"]
  },
  "coding_basis": "complete",
  "amendments": [],
  "proposals": [],
  "doubts": [{"where": "context, regime", "chosen": "exceptional", "alternative": "clandestine",
              "why": "the park is legal but confined to one company's island; the secrecy is commercial"}]
}
```

In a work coded in units: `units` lists each unit; each action's `unit` is a label; each
participant's `units` lists the labels it appears in and its `narrative_role` is
`[{"unit": "Egghead", "value": "protagonist"}, {"unit": "Wano", "value": "minor"}]`.
