# Pilot: output format and works (fact coders and judgement analysts)

Two coders (A and B) independently code the same 20 works with `1_foundations.md`, `2_facts.md`
and `3_judgements.md`. Each coder is run as two agents of 10 works (A1, A2, B1, B2); each agent then does the value
judgement analysis of its own works, as their judgement analyst. The coders
never see each other's output. Each agent writes to its own folder, `pilot/<agent>/`. The tension
analysts (T1, T2) work separately, with `tension_format.md`.

## Files per work

| File | Contents |
|---|---|
| `<imdb_id>.judgements.json` (first, only `central_conflict`) | on first reading the dossier, before anything else, the coder writes the file with its `central_conflict` sentence (`3_judgements.md` §3.5); the rest of the file is added later and the sentence is never changed |
| `<imdb_id>.facts.json` | the fact coding (participants, actions, relations, context, coding notes) |
| `<imdb_id>.judgements.json` | the value judgement analysis, written **after** all the fact codings of the agent's works are done, from the facts and the dossier |

And one `feedback.md` per agent (see the end).

Every action's `order` is **unique within the work** (stage 2): two actions at the same point of
the story take consecutive numbers, and in a work coded in units the numbering runs on across units
without restarting, so that every `ref` names one action.

Every value is a vocabulary term, a participant id, an action `order`, or a sentinel. No `null`:
use `not_stated`, `not_applicable`, `none` as the documents say. Slots that take several values
are always lists, even with one value. A term the coder misses goes in `proposals`, never in a
slot.

## `<imdb_id>.facts.json`

```json
{
  "imdb_id": "tt0107290",
  "title": "Jurassic Park",
  "coder": "A1",
  "participants": [
    {
      "id": "WU",
      "name": "Henry Wu",
      "kind": ["human"],
      "hybrid": "no",
      "collectivity": "single",
      "origin": "natural",
      "genetic_status": ["none"],
      "variant_origin": "not_applicable",
      "knows_origin": "not_applicable",
      "mind": "person",
      "life_stage": "adult",
      "sex": "male",
      "gender": "not_applicable",
      "expertise": ["scientist"],
      "affiliation": "corporation",
      "real_person": "no",
      "narrative_role": "supporting",
      "attitude_to_own_work": "committed",
      "method": "not_stated",
      "life_outside_work": "not_stated",
      "manner": "not_stated",
      "practical_sense": "not_stated",
      "warmth": "not_stated",
      "fixation": "not_stated",
      "mental_state": "not_stated",
      "trait_basis": {},
      "changes": [
        {"trait": "mental_state", "value": "unstable", "after": 5, "because_of": [3, "development"]}
      ],
      "evidence": ["dossier sentence for any trait not obvious from the action quotes"]
    },

    {
      "id": "ID",
      "name": "life cannot be contained",
      "abstract": "idea",
      "claim": "natural_order",
      "polarity": "asserts",
      "borne_out": "yes",
      "decided_by": ["not_applicable"],
      "built_to_test": "no"
    }
  ],
  "actions": [
    {
      "order": 1,
      "caused_by": [],
      "backstory": "no",
      "agents": ["WU"],
      "agency": "intentional",
      "act": "create",
      "stance": "not_applicable",
      "technique": ["cloning", "engineering"],
      "trait": ["whole_genome", "sex", "fertility"],
      "by_heredity": "no",
      "by_omission": "no",
      "defies": ["warning"],
      "expression": "contrary",
      "patients": [
        {
          "id": "DN",
          "role": "product",
          "consent": "not_applicable",
          "outcomes": [
            {"domain": "reproduction", "valence": "benefit", "foresight": "unforeseen"}
          ]
        }
      ],
      "purpose": ["spectacle", "contain"],
      "motive": ["orders"],
      "success": "achieved",
      "instigator": ["IG"],
      "beneficiary": ["IG"],
      "revealed_late": "no",
      "evidence": "the dossier sentence the action is coded from",
      "evidence_extra": [
        {"slot": "expression", "quote": "a sentence for a slot taken from elsewhere"}
      ]
    },
    {
      "order": 5,
      "caused_by": [4],
      "backstory": "no",
      "agents": ["NE"],
      "agency": "intentional",
      "act": "free",
      "stance": "not_applicable",
      "technique": ["not_applicable"],
      "trait": ["none"],
      "by_heredity": "no",
      "by_omission": "no",
      "defies": ["ban"],
      "expression": "not_applicable",
      "patients": [
        {"id": "DN", "role": "affected", "consent": "not_applicable",
         "outcomes": [{"domain": "liberty", "valence": "benefit", "foresight": "unforeseen"}]},
        {"id": "VI", "role": "affected", "consent": "not_applicable",
         "outcomes": [{"domain": "life", "valence": "harm", "foresight": "unforeseen", "after": 6}]}
      ],
      "purpose": ["evade"],
      "motive": ["wealth"],
      "success": "achieved",
      "instigator": ["BS"],
      "beneficiary": ["NE", "BS"],
      "revealed_late": "no",
      "evidence": "the dossier sentence the action is coded from"
    }
  ],
  "relations": [
    {
      "a": "GM", "relation": "genetic_parent_of", "b": "CH",
      "known_at_start": "secret_to_one", "revealed_late": "yes",
      "changes": [],
      "evidence": "dossier sentence"
    },
    {
      "a": "DE", "relation": "member_of", "b": "DY",
      "known_at_start": "known", "revealed_late": "no",
      "changes": [{"status": "ends", "after": 6, "because_of": [5, "development"]}],
      "evidence": "dossier sentence"
    }
  ],
  "context": {
    "prominence": "plot_theme",
    "based_on_real_events": "fiction",
    "time": "contemporary",
    "regime": "clandestine",
    "access": "not_applicable",
    "realism": "impossible",
    "register": ["dramatic"],
    "audience": "family",
    "social_axis": ["none"],
    "practice_at_end": [{"of": "DN", "value": "contained"}]
  },
  "coding_basis": "complete",
  "proposals": [
    {"slot": "purpose", "term": "new_term", "definition": "...", "why": "the case it was needed for"}
  ],
  "doubts": [
    {"where": "action 4, consent", "chosen": "no_one", "alternative": "proxy", "why": "the rule did not decide because ..."}
  ]
}
```

Notes:
- The five portrayal traits, `life_outside_work`, `attitude_to_own_work` and `method` apply only as the documents say (otherwise
  `not_applicable`). Abstract participants carry only `id`, `name`, `abstract` (`knowledge` ·
  `idea` · `practice`), and for ideas `claim`, `polarity`, `borne_out`, `decided_by`, `built_to_test`.
- A filled portrayal trait (`manner` to `mental_state`) records its basis in `trait_basis`, e.g.
  `{"manner": "label", "mental_state": "plot"}`; a label is quoted in `evidence` with its source tag
  ("a brilliant but eccentric scientist [wikipedia_en]"). `trait_basis` is `{}` when none is filled.
- An outcome that happens later than its act adds `"after": <order>`.
- `beneficiary` and `defies` are coded on every action with an intentional agent, genetic or not
  (`2_facts.md` §2.4, §2.10). The second action above is not genetic and still has both.
- Leaving someone in peril whom the agent could help is the help declined (`care` or `free`,
  success `stopped`), `2_facts.md` §2.3.
- When the story contrasts societies, `regime` and `access` are lists of
  `{"society": "<participant id>", "value": "..."}`. `practice_at_end` is always a list of
  `{"of": "<participant id>", "value": "..."}` entries, one per practice, product or pathogen whose
  fate the story shows, even when there is only one.
- `defies` is `["none"]` when the dossier mentions no warning, objection, ban or refusal.
- Membership (`member_of`, `works_under`) goes in `relations`.
- `changes` lists trait changes; empty when none.
- `doubts` records every place where the rules did not decide the value. It is as important as the
  coding.

## `<imdb_id>.judgements.json`

```json
{
  "imdb_id": "tt0107290",
  "analyst": "A1",
  "central_conflict": "one sentence, written on first reading the dossier, before the fact coding, never changed (3_judgements.md §3.5)",
  "judgements": [
    {"element": "action", "ref": 1, "judgement": "condemned", "direction": 1, "direction_reason": "the cloning advances genetic intervention", "cues": "facts and cues that support it", "evidence": ["action 6", "dossier sentence"]},
    {"element": "participant", "ref": "ID", "judgement": "endorsed", "direction": -1, "direction_reason": "the idea holds the practice should be stopped", "cues": "...", "evidence": ["..."]}
  ],
  "fate_earned": [
    {"participant": "NE", "action": 6, "fate_earned": "yes", "fate_just": "yes", "cues": "..."}
  ],
  "scientist_ethics": [
    {"participant": "WU", "ethics": "indifferent", "cues": "...", "changes": []}
  ],
  "judgement_changes": [
    {"participant": "HA", "value": "contested", "after": 7, "because_of": [6, "development"]}
  ],
  "derived": {
    "science_valence": "negative",
    "heredity_stance": "unmarked",
    "overall_portrayal": "negative",
    "identity_stance": "unmarked",
    "working": "the elements, directions and tier that decided it"
  },
  "analyst_reading": {"value": "negative", "reason": "one sentence: how you read the work's portrayal as a whole"},
  "derived_by_unit": {},
  "proposals": [],
  "doubts": []
}
```

**The minimum set** (`3_judgements.md` §3.1) must always be in `judgements`: every action that
ends a participant's story, every action by a protagonist or an antagonist with a harm outcome for
another participant, and every protagonist and antagonist. Elements not listed are `not_judged`;
`unmarked` means the element was examined and no clear judgement could be inferred. Add
`"minimum_set": "yes"` to each judgement that belongs to the minimum set.

Every judgement carries a `direction` (`1`, `-1` or `0`, the analyst's judgement under
`3_judgements.md` §4) and a one-line `direction_reason` (brief also for `0`). The derived values are
computed by the analyst with the rule in `3_judgements.md` §4 and its working shown, so that the rule
itself is tested. `analyst_reading` is required: the analyst's own reading of the portrayal, recorded
after the derivation and never used to change it. In a series coded in units (`1_foundations.md`, Units),
every action and every judgement carries `"unit": "arc"` or `"unit": "<episode title>"`, and
`derived_by_unit` holds, for each unit, its own `science_valence`, `heredity_stance`,
`overall_portrayal`, `identity_stance`, `working`, `central_conflict` and `analyst_reading`, and
`"kind": "arc"` or `"kind": "episode"`;
`derived` then pools the units by the rule in `1_foundations.md` (Units: each arc one vote, all
stand-alone episodes together one vote). In every other work `derived_by_unit` is `{}` and no `unit` is written. The analyst must not look up the work's existing
`overall_portrayal` in `data/titles/`.

## `feedback.md` (one per agent)

1. For each work, two or three lines: what was hard to code and why.
2. Rules that were unclear, contradictory, or that the coder had to interpret (cite the section).
3. Vocabularies: missing terms (with the cases), terms never used, terms hard to tell apart.
4. What the coding misses that matters for the objectives (the work's perspective on genetics;
   clustering the works; typical plots, scientist types and the conflicts that drive the stories,
   as results), and what it records that seems useless for them.
5. Whether writing `central_conflict` first was easy, and whether the coding later made you want
   to change it (do not change it; say why here).
6. The changes the coder would make, ranked by importance.
7. Time and effort: which parts took most of the work.

## The 20 works

Chosen to cover films, episodes and a series, every decade from the 1920s, the four scope
groups, comic and children's works, real events, a mention, positive works, and many kinds of
scientists. Excluded: the 24 works first listed for the pilot in `1_foundations.md` (now kept as a
validation set for the tension rules), the examples (*Jurassic Park*, *The Bad Seed*) and the
works the round-2 reviewers coded.

| Agent | IMDb | Work | Why |
|---|---|---|---|
| A1, B1 | tt0017621 | Alraune (1928) | silent; insemination experiment; nature/nurture |
| A1, B1 | tt0220107 | Tomorrow's Children (1934) | eugenic sterilization; the state as agent |
| A1, B1 | tt0076210 | The Island of Dr. Moreau (1977) | the classic mad scientist; hybrids |
| A1, B1 | tt0083658 | Blade Runner (1982) | corporate creator; created beings as persons |
| A1, B1 | tt0093815 | Life Story (1987) | real events; discovery; competing scientists |
| A1, B1 | tt0708806 | Star Trek TNG "The Masterpiece Society" (1992) | episode; eugenic society |
| A1, B1 | tt0751116 | The X-Files "Eve" (1993) | episode; clones; nature/nurture |
| A1, B1 | tt0110216 | Junior (1994) | comedy; genetics only mentioned (S11) |
| A1, B1 | tt0114508 | Species (1995) | government scientists; hybrid alien |
| A1, B1 | tt0117108 | Multiplicity (1996) | comedy; cloning a layman |
| A2, B2 | tt0130423 | The Third Twin (1997) | forensics; secret military experiment; scientist heroine |
| A2, B2 | tt0190641 | Pokémon: The First Movie (1998) | children; the created being rebels |
| A2, B2 | tt0345061 | Code 46 (2003) | genetic-compatibility law; regime |
| A2, B2 | tt0335121 | Godsend (2004) | cloning a dead child; hidden motive |
| A2, B2 | tt1244659 | Extraordinary Measures (2010) | positive; real events; scientist-entrepreneur |
| A2, B2 | tt1216520 | Womb (2010) | cloning a lover; rearing relations |
| A2, B2 | tt1598778 | Contagion (2011) | positive; public-health scientists |
| A2, B2 | tt1756750 | Starbuck (2011) | 533 donor children; relations; no scientist |
| A2, B2 | tt2798920 | Annihilation (2018) | mutation without an agent; female scientists |
| A2, B2 | tt2758950 | Helix (2014) | series; corporate virus research |
