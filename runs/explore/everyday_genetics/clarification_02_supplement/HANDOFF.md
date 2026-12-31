# Handoff to R011 and R012

Dated 2026-12-31. No coding has been started. No file of R011 or R012 was changed: each session applies what concerns it.

## Authoritative files

All under `/Users/jose/analyses/film_and_genetics/runs/explore/everyday_genetics/`. If two differ, the higher one holds.

| # | file | for |
|---|---|---|
| 1 | `clarification_02_supplement/README.md` | final rules, measures and sensitivity analyses |
| 2 | `clarification_02_supplement/examples.csv` | 62 coded examples; use this table only |
| 3 | `clarification_02_supplement/HANDOFF.md` | this note |
| 4 | `clarification_02/README.md` | full definitions of the three variables |
| 5 | `clarification_02/implications.md` | details on R011 queries and the R012 draft sheet |
| 6 | `handoff.csv`, `addendum_01/handoff_addendum.csv` | whether the application is present; dates and lags |
| 7 | `addendum_01/layers.csv` | the genetic step of each application (`genetic_contribution`) |
| 8 | `clarification_01/README.md`, section "Lager" | lager dates and the sentence to state with them |

Do not code from: the examples of clarifications 01 and 02, or `explicit_recognition` and `not_recognition` in the addendum.
Each folder has its own `CHECKSUMS.txt`; check with `shasum -a 256 -c CHECKSUMS.txt` inside the folder.

## R011

1. **Nothing to repeat.** Queries, sample, candidates and readings stand.
2. Its pattern `[attribution]` finds nearby genetic words. Do not report it as attribution, mechanism or `genetic_terminology`.
3. Pass on to R012, for each candidate, **which queries found it**, and whether the dialogue is translated if that is known.

## R012: before the sheet is frozen

### 1. Parallel criteria on both sides

Replace the single slot `basis`, and `credit`, by separate questions, asked in the same words of every practice, genetic or not:

| level | question | tumour test | tumour scan |
|---|---|---|---|
| product | is only the product or result named? | "the results are back" | "the pictures are back" |
| procedure | is the procedure named? | "a HER2 test" | "an MRI", "a CT scan" |
| terminology | is a word of the underlying science used? | "gene", "mutation" | "radiation", "magnetic field" |
| mechanism | is the scientific step explained? | "extra copies of one gene drive your tumour" | "bone stops the rays and soft tissue lets them through" |
| credit | is the discipline, or someone identified with it, credited? | "the genetics laboratory" | "the physicists who built it" |

- **The same threshold on both sides.** The name of a procedure is never an explanation, for genetics or for the comparison. If "CT scan" were enough for one side, "HER2 test"
  would have to be enough for the other.
- **Names that contain a science word** ("DNA test", "genetic test", "X-ray", "radiotherapy") count as terminology on both sides. Tag them
  `[procedure]` and repeat the result without them on both sides.
- **Technical identifiers** (HER2, HLA; MRI, CT) are `abbreviation_only` on both sides.
- **Fix beforehand, for each comparison practice:** its underlying science, its list of words, its step and which professions belong to
  the discipline. Make the lists of similar breadth, with variants, and freeze them before any scene is read.
- Compare each level with the same level. Do not add levels into a score.
- Ask readers about "the science behind it", without saying which practices are genetic. A script then assigns the genetic and breeding values from the quoted words.

### 2. Selection: titles found without the scientific term

A search that requires a term cannot give an unbiased estimate of how often that term appears. **For the primary terminology comparison, use titles found by at least one pattern with no genetic term,
breeding term or technical identifier.** Report the others apart. Apply the same rule to the comparison practices: a title found by "x-ray" cannot show how often X-rays are named.

This removes the bias of requiring the word. It does not make the sample complete: works with no dialogue about the practice are still missed.

| application | independent R011 queries | depend on a term, or mix both |
|---|---|---|
| scrapie-resistant sheep | `disease_resistant_flock`, except "resistant breeds" | `animal_dna_test` |
| lager yeast | `starter_kept`, `yeast_any`; "our yeast", "stole the yeast" in `yeast_strain` | "strain of yeast" in `yeast_strain` |
| hepatitis B vaccine | `hepatitis_vaccine` | none |
| newborn screening | heel prick, Guthrie test and newborn screening in `newborn_blood_test` | PKU in `newborn_blood_test` |
| insulin | `insulin`, `insulin_source` | none |
| stem-cell donor | `marrow_match`; tissue type in `tissue_typed` | HLA in `tissue_typed` |
| kidney | `organ_match`; tissue type in `tissue_typed` | HLA in `tissue_typed` |
| tumour profiling | `treatment_fitted`, `typed_tumour_drug` | HER2, EGFR, KRAS, BRAF, BCR-ABL and "ALK gene" in `tumour_marker` |
| inherited cancer risk | preventive mastectomy, "runs in the family" in `cancer_risk` | BRCA in `cancer_risk` |
| hybrid maize | "detasseling" in `hybrid_maize`; "save the best seed" in `crop_variety` | the rest of both |
| police DNA database | `trace_compared`, `sample_taken` | `dna_police` |
| typing of food germs | serotype, phage typing and PulseNet in `food_germ_typed` | "same strain" in `food_germ_typed` |

- Where a query mixes both, the decision needs the pattern that matched, not only the name of the query.
- An independent query finds a candidate. A reader must still confirm that the application is present.
- **Three applications are bound to their words by the inclusion rule itself:** police DNA (DNA must be compared), germ typing (DNA or genome must be compared) and hybrid maize
  (hybrids, crossing or bred seed must be referred to). Independent searches do not solve this. Leave them out of the primary terminology comparison, and report
  their mechanism and attribution.

### 3. Fields to add

`mechanism_recognised`, `genetic_terminology`, `terms_quoted`, `genetics_attribution`, `attribution_quoted`, `evidence_source`, `dialogue_translated`,
`procedure_named`, and `found_without_term` (kept from readers). Tags: `[classification]`, `[title]`, `[dna_title]`, `[bioengineered]`, `[procedure]`,
`[unlisted]`.

## Still to be settled by R012, with the curator

1. **Who belongs to the comparison discipline?** A radiologist may count as the parallel of a clinical geneticist (`yes`) or of a breeder (`related_only`). This moves the attribution
   comparison directly. Recommendation: `yes` only if the work names the discipline chosen for that practice.
2. **What remains of the main comparison** once term-found titles are set apart. Some settings may fall below the minimum of 3 works a side. Count the available titles before freezing the plan,
   without reading them.
