# Pilot: output format for the tension analysts (T1, T2)

Two tension analysts independently analyse the same 20 works (the list is in `format.md`) and record the
elemental tensions each stages, with `tension_sheet.md` as their only list. The evidence is the
dossier, `data/dossiers/<imdb_id>.md`, read as the fact coders read it: only what it states. Each
analyst writes to its own folder, `pilot/<analyst>/`.

The analysts do not read `6_tensions.md`, `5_prototypes.md`, the codings of the fact coders
(`pilot/A1` … `pilot/B2`), each other's folder, or `round2/`. They work from the dossier, not
from the fact coding, so that their analysis is independent of the computed one.

## `<imdb_id>.tensions.json`

```json
{
  "imdb_id": "tt0107290",
  "title": "Jurassic Park",
  "analyst": "T1",
  "tensions": [
    {
      "tension": "1.1",
      "name": "knowledge and power",
      "centrality": "central",
      "poles": [
        {"pole": "first", "as_staged": "humility: the scientists warn that nature cannot be controlled", "bearers": ["Ian Malcolm"], "evidence": ["dossier sentence"]},
        {"pole": "second", "as_staged": "the wonder of bringing back extinct animals", "bearers": ["John Hammond", "Henry Wu"], "evidence": ["dossier sentence"]}
      ],
      "at_stake": "how the other pole's good is visibly harmed, argued for or defied",
      "mode": "opposition",
      "answer": "pole",
      "answer_pole": "first",
      "answer_evidence": ["dossier sentence that shows the work's answer"]
    },
    {
      "tension": "new",
      "name": "a short name in your own words",
      "centrality": "secondary",
      "poles": [
        {"pole": "first", "as_staged": "...", "bearers": ["..."], "evidence": ["..."]},
        {"pole": "second", "as_staged": "...", "bearers": ["..."], "evidence": ["..."]}
      ],
      "at_stake": "...",
      "mode": "implicit",
      "answer": "open",
      "answer_pole": "not_applicable",
      "answer_evidence": ["..."]
    }
  ],
  "considered_absent": [
    {"tension": "2.1", "why": "Hammond's ambition is there, but no one's welfare is shown at stake against it until ... (or: the reason it is not staged)"}
  ],
  "confidence": "high",
  "doubts": [
    {"where": "1.1 against 4.2", "why": "the threat is made by humans, so ..."}
  ]
}
```

Rules:
- `tension`: a number from the sheet (the most specific that fits: `2.3.1` rather than `2.3`), or
  `new`. A work can stage several tensions, and one scene can stage two, but one conflict gets
  a second number only with its own bearer or scene (the sheet's "One conflict, one number"). List
  every tension that is present by the sheet's rule (one pole carried, the other pole's good
  visibly at stake). A number may appear twice for two distinct conflicts, each with its own
  bearers and answer; add `"conflict": "a short label"` to both entries to tell them apart.
- `poles`: always two, `first` and `second` in the order the sheet gives them; `as_staged` says
  how this story stages the pole; `bearers` are the characters (or groups) who carry it, by the
  names the dossier uses, or `["the viewer"]` for the unstaged pole of an implicit tension (the
  harm must still fall on someone the story shows: list them in `at_stake`).
- `centrality`: `central` (by the sheet's test: it launches the genetic thread's main plot and is
  staged again, or the climax is set in it, or the resolution settles it; several can be) ·
  `secondary` (a premise, a backdrop, a one-scene debate, a closing vow, a conflict that arises
  only in the last scene).
- `mode`: `dilemma` · `opposition` · `implicit`. A character who changes sides is not a dilemma
  (the change shows the answer); class 4 is `opposition` unless someone hesitates to struggle.
- `answer` after a twist that dissolves the conflict: the side the work argued before the twist;
  `open` only if it never chose.
- `answer`: `pole` · `compromise` · `open` · `tragic` · `no_ending` (classes 1, 2, 3, 7); for
  class 4 (4.1 and 4.2) `overcome` · `survived_at_cost` · `lost` · `no_ending`; for class 5 `pole`
  (the account the story world bears out) · `compromise` (both, in part) · `open` · `no_ending`;
  for 6 `brother` · `included` · `tolerated` · `attacked`. `no_ending` only when the dossier gives
  no ending and the work has not shown its side (`open` is a work that leaves it unsettled). `answer_pole` is `first` or `second` when the answer is `pole`, else
  `not_applicable`. For 2.4, `first` is the creature's claim (owed care and freedom).
- `considered_absent`: the listed tensions you weighed for this work and rejected, with the
  reason. It shows that a tension can be absent; do not list every tension on the sheet, only those
  the story brushes against.
- `confidence`: `high` · `medium` · `low`: how well the dossier supports your analysis.
- No `null`: use `not_applicable`, `none` or an empty list.

## `feedback.md` (one per analyst)

1. For each work, one or two lines: what was hard to read and why.
2. Tensions on the sheet that were unclear, overlapping or hard to tell apart (with the cases).
3. The `new` tensions you recorded, grouped if several works share one.
4. Whether the presence rule (the other pole's good visibly at stake) worked, and where it did not.
5. Whether the dossiers carry enough of the story to read the tensions; what was missing.
6. The changes you would make to the sheet, ranked.
