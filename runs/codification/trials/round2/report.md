# Round 2 report: the conflicts loop

2026-12-15. Four coders (A1 Opus and A2 **Sonnet** with sheet A; B1, B2 Opus with sheet B), 12
works (anchors *Okja*, *Code of a Killer*, *Never Let Me Go*, *Annihilation*; round 2 of
`../round0/works_r2.json`), none cited in the documents or sheets. Each coder had its own scratch
folder. All outputs passed validation. Tables: `comparison.md`.

## 1. Measures

| | A1–A2 (Opus–Sonnet) | B1–B2 (Opus–Opus) | A against B | Round 1 (A / B / across) |
|---|---|---|---|---|
| presence, by code | 0.81 | 0.82 | 0.78 | 0.94 / 0.96 / 0.84 |
| presence, by kind | 0.87 | 0.91 | 0.86 | 0.95 / 1.00 / 0.87 |
| presence, by family | 1.00 | 0.96 | 0.92 | 0.92 / 1.00 / 0.88 |
| answer | 0.74 | 1.00 | | 1.00 / 0.92 |
| `borne_out`, mode | 1.00 | 1.00 | | |
| centrality | 0.88 | 0.86 | | 0.90 / 0.79 |

Informativeness: 2.1–2.25 entries per work (round 1: 2.7–2.9); the same spread over families;
a quarter to a half of the MT entries `open`.

## 2. Reading the numbers

- **The drop from round 1 is the honest figure.** Round 1 was inflated (examples naming trial works,
  one model, a shared scratch folder). With clean works, α by code fell to about 0.8, by kind to
  about 0.9.
- **The model was not the source of the agreement.** The mixed pair (Opus–Sonnet) agrees as well as
  the Opus pair (0.81 against 0.82 by code), so the agreement comes from the sheets and the facts,
  not from one model agreeing with itself.
- **Fewer entries per work is expected,** not a loss of informativeness: the decisions of round 1
  narrowed the genetic thread (*Code of a Killer* now has none, as ruled) and the scene test turns
  weak tensions into violations (*Never Let Me Go* is now MV-dignity for all four coders).
- **The targets of `trial_plan.md` §8 are met:** α ≥ 0.8 at the kind level (0.87, 0.91) and ≥ 0.67
  by code (0.81, 0.82).

## 3. Where coders differed

| Work | Difference | Source |
|---|---|---|
| *Lilo & Stitch* | the maker's escaped creature: MV-welfare (team A) or MV-security (team B) | the sheets give different goods for a public danger |
| *Looking for Eternity* | the grandfather's wish to destroy the embryos: MT-C1 (A1, B1, B2) or MT-A1 (A2) | a thin first pole (he gives no reason) |
| *One Piece* (two units) | five or six entries per coder, varying in the Whole Cake Island unit | a long, eventful arc |
| *Okja*, *Orbiter 9* | single secondary entries (MV-knowledge, MV-belonging, MT-C1) | thresholds for secondary misdeeds |

## 4. The structural question: harms done to or by a made being

All four coders, unprompted, raised the same problem with decision 15 (the narrower genetic
thread): many works harm a genetically made being, or let one harm others, by ordinary means
(slaughter, capture, a made creature killing people). Read literally, none of these is "a genetic
change", so the rule would exclude them; but all four coders included them, because the sheets'
own *Jurassic Park* example counts them. Agreement is high because all four read it the same way;
the rule as written says otherwise. It needs a ruling (see the message to the curator).

## 5. Smaller points raised in both teams

- No `not_stated` for a violator whose fate the work does not give (MV `outcome`, and inside
  `mixed`), and none for `claimed_good` ("none" now stands for both "plain cruelty" and "not
  stated").
- MT-B3's second pole: welfare in one place, security in another (sheet B, and the cause of the
  *Lilo & Stitch* split).
- Whether one argued line is enough for an account (AC).

## 6. Cost

About 190,000–270,000 tokens per coder for 12 works (Sonnet the cheapest and fastest: about
190,000 tokens in four and a half minutes against eight to ten for Opus).
