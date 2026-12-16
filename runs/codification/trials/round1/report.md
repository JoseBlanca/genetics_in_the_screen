# Round 1 report: the conflicts loop

2026-12-15. Four coders (A1, A2 with sheet A; B1, B2 with sheet B), 12 works (4 anchors and the
8 works of round 1), the shared fact codings of stages 2 and 3. All outputs passed validation.
Full tables: `comparison.md`; per-team disagreements: `disagreements_A.md`, `disagreements_B.md`;
the coders' feedback: `<coder>/feedback.md`.

## 1. Measures

| | A1–A2 | B1–B2 | A against B (pooled) |
|---|---|---|---|
| presence, by code | 0.94 | 0.96 | 0.84 |
| presence, by kind | 0.95 | 1.00 | 0.87 |
| presence, by family | 0.92 | 1.00 | 0.88 |
| answer (entries both coded) | 1.00 | 0.92 | |
| `borne_out` | 1.00 | 1.00 | |
| mode | 1.00 | 0.84 | |
| centrality | 0.90 | 0.79 | |

Informativeness: 2.7–2.9 entries per work for every coder; the same spread over families (about
half MV, a quarter MT, the rest AC and NV); a third to a half of the MT entries left `open`.

Cost: about 215,000 tokens per coder for the 12 works (the sheet read once), about 18,000 per work.

## 2. Reading the numbers: why they are probably too high

The agreement is far above the pilot's (α 0.85 on presence between the tension analysts). Part of
it is real (a decision key, closed lists, shared facts), but four things inflate it:
1. **The same model** for all four coders: shared biases agree with themselves (`trial_plan.md` §7
   foresaw a different model from round 2).
2. **Shared fact codings:** the coders start from the same participants and actions, so they
   segment the conflicts alike. That was the design (one layer at a time), but it means α measures
   the conflicts sheet given the facts, not the whole pipeline.
3. **Examples that name trial works.** Sheet A's appendix uses *Never Let Me Go* (an anchor) and
   *Hawaii Five-O* "Three Dead Cows" (a round 1 work) as examples; sheet B uses *Never Let Me Go*.
   Every coder said they followed the example against their own reading of the dossier.
4. **A shared scratch folder:** the coders' helper scripts were in one folder, and some were
   overwritten by another coder's. Only scripts, not codings, but independence was not clean.

## 3. Where the sheets differ (the useful signal)

Almost every disagreement is between the teams, not within them, so it comes from the sheets:

| Work | Team A | Team B | What decides it |
|---|---|---|---|
| *Hawaii Five-O* "Three Dead Cows" | MT-B3 (the Army's weapon: one against many) | MT-B1 (my own against others) | how a state's deterrent is placed: by a count or by the circles |
| *I'm Not Jesus Mommy* | MV-received order (the cloning condemned) | MT-A1 (the cloning weighed) | whether the work grants the mother's aim |
| *Okja*, the ALF's plan | MT-B3 (the mission against Okja) | MT-C1 (Okja used as a means) | sheet B's key asks "is a being the means?" before the circles |
| *Okja*, the lies | MV-knowledge ×2 (A1, A2, B2) | absent (B1) | |
| *The Good Fight*, the FDA rule | MT-D1 (A1, B1, B2) | MV-welfare (A2) | whether the work grants the rule |

## 4. What every coder raised (for the editors and the curator)

The same problems came up in all four feedback files, with both sheets:
1. **Tension or violation when one side is barely voiced.** "A dispute the work lets stand is a
   tension" turns a one-line objection into a tension; "some weight" (MT-C1 against MV-dignity) has
   no bar. This is the main validity question of the round.
2. **A person who acts as the instrument of heredity** (*La Bête Humaine*: an inherited seizure
   kills): all four coded NV, but no rule says so.
3. **NV with no harming act** in the fact coding (a disease that starts the plot).
4. **Mixed outcomes of a violation** (some violators punished, others escape; repentance shown only
   by a confession).
5. **Thin units** in a series (a unit described in one sentence): whether to code it, and its
   centrality.
6. **Missing vices** (breaking a taboo such as incest; a bond broken by an outsider: Mija and Okja)
   and `whose` values.
7. **A work that mocks a view instead of condemning it** (*Dobie Gillis*).
8. **Length:** both sheets felt 30–50% too long; the near-miss tests should be grouped by family;
   the per-entry fields that thin dossiers rarely support (`authority`, `legitimacy`, facets) are
   guesses.

## 5. For the curator

- **A sample to read** (where the teams disagree most): *Okja*, *Hawaii Five-O* "Three Dead Cows",
  *I'm Not Jesus Mommy*.
- **Point 1 above** is a question of rule, not of wording: when does a barely voiced side make a
  tension rather than a violation? The editors will propose an answer; the decision is yours.

## 6. Changes for round 2

- Each coder gets its own scratch folder inside its trial folder.
- No sheet may use a trial work (anchor, round or held-out) as an example; the draw also excludes
  works named in the sheets.
- One coder in one team uses a different model.
- The editors (one per team) revise the sheets from their own team's outputs and feedback.
