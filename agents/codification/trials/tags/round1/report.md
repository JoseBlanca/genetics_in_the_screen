# Tags trial, round 1: report

2026-12-16. 21 works, four coders (A1, A2, B1 Opus; B2 Sonnet), 48 tags hand-coded per work;
27 tags derived by `../derive_tags.py`. Comparison: `comparison.md`. All 84 files valid.

## 1. Hand coding

| | within A | within B (Sonnet) | across |
|---|---|---|---|
| pooled α, all tags | 0.955 | 0.922 | 0.906 |
| pooled α, tags with at least 3 works yes | 0.950 | 0.916 | 0.897 |

About five tags per work (4.6–5.2), *Stargate SG-1* 14–20 (a series is coded as a whole). With 21
works many tags have no yes at all (`nazi`, `zombies`, `apes`, `post_apocalyptic` …): their
reliability is not measured here.

Tags below 0.8 across the sheets: `mutants` (0.60: sheet B counts accidental and undesigned change,
sheet A does not), `genetic_discrimination` (0.64), `twins` (−0.01: clone doubles and quadruplets),
`dystopian_future` (0.49: *Never Let Me Go* is an alternative past, not a future), `pets` (0.00:
Stitch adopted as a dog), `gmo` and `b_movie` (0.78).

Recurring in the coders' feedback: the audience tags and `b_movie` rest on facts the dossiers rarely
state; `bioweapon` and `lab_escape` stretched to made creatures and to escapes from ships;
`genetic_disease` against `heredity` for inherited conditions never named as a disease.

## 2. Calibration of the derived tags

Most derivations agree with the coders' majority on 19–21 of 21 works (`genetic_engineering`,
`cloning`, `human_enhancement`, `mutants`, `dna_identification`, `engineered_pathogens`,
`human_experimentation`, `based_on_true_story`). The disagreements:

- `children_family` (derived 9, coders 1) and `teen` (derived 2, coders 0): the facts' `audience`
  is "family" for works no coder would call family films (*Stargate SG-1*, *Hawaii Five-O*,
  *The Lost World*), and has no teen value. The mapping fails.
- `nature_nurture` (derived 5, coders 1): the AC-H1 entries add *La Bête Humaine*, *Lilo & Stitch*,
  *One Piece* and *The Marching Band*, which the coders did not tag.
- `eugenics` (derived 2, coders 0): Poppy's mate refusal in *Dobie Gillis* (eugenics without
  technology, `2_facts.md`) and the Harcesis ban in *Stargate SG-1*.
- `genetic_discrimination` (derived 4, coders 2), `genetic_disease` (6 against 4).
- Missed by the facts: *Annihilation*'s cloning (no `cloning` technique on the doubles),
  *The Good Fight*'s gene therapy (technique `none`), *Never Let Me Go*'s dystopia (time `past`),
  *Eureka*'s evolution, *Okja*'s animal experimentation, *Looking for Eternity*'s human
  experimentation.
