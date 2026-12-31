# Recognition of genetics: clarification 02, for R011 and R012

Dated 2026-12-31. It replaces clarification 01 for coding. Clarification 01 and all earlier frozen files are kept unchanged.
All examples are invented. No film frequency or empirical result was consulted.

## What is measured

| variable | question | what it is not |
|---|---|---|
| `mechanism_recognised` | Does the work make the genetic step visible? | the use of genetic words |
| `genetic_terminology` | Does the work use genetic or breeding words for the application? | an explanation |
| `genetics_attribution` | Does the work present genetics as the discipline or professional activity behind the application? | whether the person really is a geneticist |

First decide whether the application is present (`counts_if` and `does_not_count` in `../handoff.csv`; for `EG-ADD-01`, the
note in `../addendum_01/handoff_addendum.csv`). If it is absent, all three are `not_applicable`. Then code each variable from its own
evidence. **Never infer one from another.**

With partial evidence, such as a synopsis, a positive value may be given, but `no` and `none` may not: write
`not_determinable`. Words in a synopsis are the synopsis writer's. They support terminology or attribution only if quoted
from the work.

## 1. Mechanism: `yes`, `no`, `unclear`

Unchanged. Test: could a viewer with no training say, from the work alone, that something inherited, or something in the genes
(of a person, animal, plant, tumour or microbe), makes the difference? For selection and breeding, the work must convey that parents or
strains are chosen or crossed *so that a trait is passed on*. For other uses, the step is the `genetic_contribution` in
`../addendum_01/layers.csv`. A cross or a kept strain, with no hint of why, is `unclear`.

## 2. Terminology: `genetic_term`, `breeding_term`, `abbreviation_only`, `none`, `unclear`

**Only words of the work count:** dialogue, narration, titles, signs, labels. The coder's own description never counts. If
"a breeder" is the coder's word for someone seen with sheep, there is no term. Record the words in `terms_quoted`. A value other than
`none` or `unclear` with no quoted word is an error.

| value | listed words |
|---|---|
| `genetic_term` | gene, genetic, DNA, chromosome, genome, mutation, heredity, inherit (biological sense), recombinant, genetically modified (GM, GMO) |
| `breeding_term` | breed, crossbreed, cross, hybrid, strain, pedigree, bloodline, line, stock, *in the breeding sense defined below* |
| `abbreviation_only` | a technical label alone: HER2, BRCA, HLA, PKU, PCR |

If several apply, give the first in this table. The order is a rule for choosing, not a scale of quality.

### Variants
- **They count** when they come from a listed word and keep its sense: *genes, genetically, geneticist, chromosomal, genomic, genotype, transgenic,
  mutant, mutated, hereditary, inherited; bred, breeding, breeder, crossed, hybridise*. Equivalents in other languages count too.
- **Paraphrases do not count:** *passed on, runs in the family, takes after, in the blood, descends from, same type*. They may convey the
  mechanism, never the terminology.
- **Other senses do not count:** inheriting a house, mutant as an insult, a hybrid car, breeding as good manners.

### Breeding sense or mere classification
A word is a `breeding_term` only if the work uses it for organisms that people **choose, mate, cross, keep as a line or improve**.
If it only says which kind or descent something is, it is classification: code `none` and record the word with the tag
`[classification]`.

| word | breeding sense: `breeding_term` | classification or other: `none` |
|---|---|---|
| strain | "the strain we have kept for its flavour" | "the same strain in all the patients" |
| hybrid | "hybrid seed", "I crossed them to get this hybrid" | "a natural hybrid found in the wild" |
| breed | "bred for milk", "a breed we improved" | "what breed is your dog?", "rabbits breed fast" |
| cross | "a cross of two maize lines" | "a cross between a cat and a rug" |
| line, lineage | "we keep two lines apart to cross them" | "one lineage of the virus" |
| bloodline, pedigree, stock | "a bull of the best bloodline" | "the last of a noble bloodline", "of peasant stock" |

**A word that is not listed** (for example RNA, CRISPR, Mendel, bioengineered): do not decide alone. Code from the listed words, and
record the word with the tag `[unlisted]`, so that it is ruled on once for all applications.

If the sense cannot be told, use `unclear`. The classification sense can go with any value of the mechanism.

**No new category is added.** `none` is accurate, since no genetic or breeding term is present, and the tag keeps the word
so that these cases can be found again. A sixth value would be needed only if the curator wants to report classification terms as a result.

## 3. Attribution: `yes`, `related_only`, `none`, `unclear`

This measures **explicit narrative attribution to genetics**. It says how the work presents the person or institution, not their real training or
the scientific nature of the work. A breeder may be a geneticist and a forensic laboratory may be a genetics laboratory; the variable does not
judge that.

| as the work presents it | value |
|---|---|
| a breeder, identified only as a breeder | `related_only` |
| a breeder explicitly identified as a geneticist | `yes` |
| a police laboratory, identified only as such | `related_only` |
| a laboratory explicitly identified as forensic genetics | `yes` |
| a physician, identified only as a physician | `related_only` |
| a physician explicitly identified as a clinical geneticist | `yes` |
| someone who does genetic work, with no explicit link to genetics | `related_only` |
| someone explicitly described as doing genetic research, without the title | `yes` |
| "genetic research" credited, with no person | `yes` |
| nobody | `none` |

- **The title is not needed.** "She studies the genes of maize" or "his research is on heredity" is enough. The description must name
  genes, genetics, heredity or genomes as the *subject* of the work. Seeing someone sequence DNA, or saying that they
  do "research", is not enough. "The DNA laboratory" or "a DNA expert" is `related_only`: DNA is a genetic term, but the
  discipline is not named.
- **Where the identification may appear.** The person or institution may be identified anywhere in the work, but must be credited with *this*
  application. A geneticist unrelated to it does not count.
- `related_only` may rest on what is shown. `yes` needs words: speech, a caption, a sign, a badge.
- `unclear` is for words that cannot be made out or a credit that is ambiguous, not for doubts about real qualifications.

**A title as terminology.** "Geneticist" or "genetics institute", used where the application appears, is also a genetic word, so terminology is
`genetic_term`. Record it with the tag `[title]`. If the title was given in another scene, it supports attribution only.

## Combinations

All variables vary freely, with one limit: attribution `yes` needs genetic words somewhere in the work, though not
beside the application.

| what the work gives | mechanism | terminology | attribution |
|---|---|---|---|
| "Save seed from these and the crop comes up uneven: the young do not all take after the parents." | `yes` | `none` | `none` |
| A doctor on television: "The germ changes a little each time it is copied, so patients with the same changes caught it in one place." | `yes` | `none` | `related_only` |
| An insulin box reads "genetically engineered". | `no` | `genetic_term` | `none` |
| A sign reads "Hybrid seed sold here". | `no` | `breeding_term` | `none` |
| Someone known from an earlier scene as a geneticist says: "The two samples match." | `no` | `none` | `yes` |
| "The institute's genetic research gave us this vaccine." | `no` | `genetic_term` `[title]` | `yes` |

What this means for work already done in R011 and R012, and what stays ambiguous, is in `implications.md`.
`examples.csv` has the 36 examples of clarification 01, revised, and 16 new ones. `changes.csv` lists every change.

## Fields to record

`mechanism_recognised`, `genetic_terminology`, `terms_quoted` (words, with `[classification]`, `[title]` or `[unlisted]`; `none` if there are none),
`genetics_attribution`, `attribution_quoted` (words or scene; `none`), `evidence_source` (complete work, dialogue, synopsis). Do not
add the variables into a score.

## Change log

| what | clarification 01 | clarification 02 |
|---|---|---|
| evidence for terminology | not said that the coder's description does not count | only words of the work count, and they are recorded |
| variants of listed words | not stated | count if they keep the sense; paraphrases never count |
| strain, hybrid, breed and similar | always `breeding_term` | only in the breeding sense; classification is `none`, tagged |
| *cross*, *line* | not listed, though used in an example | listed, in the breeding sense |
| *GM*, *GMO*, *inherit* | implied | listed |
| attribution | examples of professions | explicit narrative attribution; research without the title counts |
| identification in another scene | not stated | counts for attribution, not for terminology |
| examples | 36 | 36 revised (6 with changed coding, 1 with wording only) and 16 new |

The first version of these rules was fixed at the time in `work/definitions_before_reading_R011_R012.sha256`, before the R011 queries and the R012
drafts were read. Three points were added after reading them, none from results: unlisted words, "DNA laboratory", and the pointer to
`layers.csv`.

### Examples whose coding changed

| example | text (clarification 01) | variable | from | to |
|---|---|---|---|---|
| `EG-FOOD-06a` | A breeder keeps only rams whose lambs resist the disease | genetic_terminology | `breeding_term` | `none` |
| `EG-INDU-01a` | A brewer guards a yeast because each batch grown from it keeps the same character | genetic_terminology | `breeding_term` | `none` |
| `EG-TEST-01a` | Parents learn that both passed the condition to the child | genetics_attribution | `related_only` | `none` |
| `EG-IDEN-01a` | An officer explains that nobody but an identical twin shares the profile because it comes from the parents | genetic_terminology | `genetic_term` | `none` |
| `EG-SURV-01c` | 'It is the same strain in all the patients' | genetic_terminology | `breeding_term` | `none` |
| `EG-FOOD-01b` | A geneticist shows farmers the cross that she bred | mechanism_recognised | `yes` | `unclear` |

Reasons and the wording changes are in `changes.csv`.
