# What clarification 02 means for R011 and R012

Dated 2026-12-31. Read for this note: the briefs, the protocols, `queries.toml`, the ID maps, the search code, the blind sheet and the column names of the
candidate tables of R011; all drafts of R012. **Not opened:** R011's READMEs, its counts, readings, validation reports and candidate rows. No frequency was
seen. No file of R011 or R012 was changed, and no coding was started.

## Summary

| | needs to change? |
|---|---|
| R011 queries (frozen) | no, but three labels must be read with care |
| R011 sample and candidates (frozen) | no new draw: recognition was not used to select |
| R011 readings done | no: they judged whether the application is present, not recognition |
| R011 blind validation (not launched) | no: its `science_named` is not `genetic_terminology` and must not be converted to it |
| R012 sheet, main comparison and list of science words (drafts) | **yes, before they are frozen** |

No recognition coding under clarification 01 was found, so nothing needs recoding.

## R011

1. **The pattern called `attribution` finds terminology, not attribution.** It marks a genetic word within 6 lines. R011 already says that only
   a reader can decide what the word refers to. In the new variables it is a hint for `genetic_term` only. It cannot serve for
   `genetics_attribution` or `mechanism_recognised`.
2. **Its word list differs from ours.** It lacks *inherit*, *genotype* and *GM* alone, and has *RNA, CRISPR, Mendel* and *bioengineered*, which are not ruled on.
   It holds no breeding terms, so "genetic word near: no" does not mean that terminology is `none`.
3. **"Same strain" (`food_germ_typed`, `germ_typed`).** These words classify a germ. They give no terminology and do not show DNA
   typing. The map rates `food_germ_typed` as a full fit to `EG-SURV-01`; treat such titles as candidates until a reader confirms the application.
4. **"Strain of yeast" (`yeast_strain`)** also finds wild or merely different yeasts. The reader decides between the breeding sense and classification.
5. The note "not recognition by the addendum" in `id_map_addendum.csv` refers to a criterion now replaced. The queries it marks stay as they are.

### The query can decide the terminology in advance

This matters most for comparing applications. When a title is found *because* of a word, terminology is not free to vary:

| found by | terminology is almost fixed at |
|---|---|
| `dna_police`, `dna_kinship`, `dna_exoneration`, `dna_of_the_dead`, `genetic_counsel`, `modified_crop_named`, `animal_dna_test` | `genetic_term` |
| HER2, EGFR, KRAS, BRAF in `tumour_marker`; BRCA in `cancer_risk`; HLA in `tissue_typed` | at least `abbreviation_only` |
| `hybrid_maize`, `choose_parents`, `cross_animals`, `breeding_stock` | mostly `breeding_term` |
| `insulin`, `hepatitis_vaccine`, `newborn_blood_test`, "a match" | free |

R011 already separates the first row. The second and third rows are not separated by it. **Do not compare the share of terminology between applications without the
query that found each title.** Mechanism and attribution are affected less.

## R012

1. **`basis` must be split.** It takes the first that holds of `named`, `name_only`, `step_shown`, `product_only`. A work that both names genetics and
   explains the step is recorded only as `named`, so the mechanism is lost. Replace it with the three variables.
2. **`step_shown` is not `mechanism_recognised`.** "Comparing the tissue of both" is a step shown, but without inheritance or genes the mechanism is `no` or `unclear`.
   If the step itself is of interest, keep it as a separate yes or no.
3. **`credit` becomes `genetics_attribution`,** with `related_only`, `none` and `unclear`. The value `scientist` in `by` does not tell a geneticist from others.
4. **Science words in `practices_draft.csv`** mix terms and mechanism ("strain differences said to be inherited") and omit breeding terms. Use the lists of clarification 02.
5. **Plot summaries.** The draft lets a summary name the science. Under clarification 02 it can support the mechanism or the presence of the use, but
   terminology and attribution need words of the work.
6. **Matched non-genetic practices need parallel questions:** is the step conveyed, is a word of its own science used, is that science credited? Without them the main
   comparison cannot be made. The words "genetic" and "breeding" cannot be used in those sheets, which also keeps readers blind.
7. **The main comparison ("names the science") must be redefined,** and the curator must decide whether `breeding_term` counts as naming the science.
8. The sampling plan and the size stay as drafted. Three variables in place of one may raise the reading cost a little; it was not estimated.

## Ambiguities that could affect comparisons

| # | ambiguity | rule for now | recommendation |
|---|---|---|---|
| 1 | "Geneticist" beside the application counts for terminology and attribution, which ties the two | counted in both, tagged `[title]` | give results with and without `[title]` |
| 2 | Is a breeding term "naming the science"? Decides much of the result for farm and brewing uses | kept as its own value | report apart; do not add to `genetic_term` |
| 3 | DNA is a public word and HLA is not, so forensic uses reach `genetic_term` more easily than transplants | as accepted | keep forensic DNA apart, as already planned |
| 4 | "DNA laboratory" names the matter and not the discipline | `related_only` | confirm: it mainly affects police and kinship uses |
| 5 | How much explanation is a mechanism? "Everyone's DNA is different" is thinner than "chosen so that the lambs inherit it" | `yes` if the step in `layers.csv` is conveyed, however briefly | test agreement on this first in the trial |
| 6 | Products made with engineered microbes: "made by bacteria", with no gene mentioned | `unclear` | confirm |
| 7 | Translated subtitles: the translator chose "strain" or "breed" | code the English words, and mark the title as translated | compare original and translated dialogue |
| 8 | Unlisted words (RNA, CRISPR, Mendel, bioengineered) | tagged `[unlisted]` | rule on them once, before coding |

Points 1, 2, 4 and 6 need the curator. The others can be tested in the trial.
