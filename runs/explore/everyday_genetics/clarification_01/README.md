# Recognition of genetics: operational clarification for R011 and R012

Dated 2026-12-31. It applies the curator's decisions on the R010 addendum. It adds to the frozen files and changes none.
The examples are invented to show the rule; none describes a real work, and no film data was consulted.

## Order of coding

1. **Is the application present?** Use `counts_if` and `does_not_count` in `../handoff.csv` (for `EG-ADD-01`, the rules in
   the addendum). If it is absent, the three variables are `not_applicable`.
2. **Code the three variables below, each on its own evidence.** No value of one implies a value of another.

Evidence is what the work itself says or shows about *that application*. The coder's knowledge, publicity and reviews do not
count. Give the quotation or scene for every value other than `no`, `none` or a sentinel.

## The three variables

### 1. `mechanism_recognised`
Does the work convey the genetic step on which the application depends?
**Test:** could a viewer with no training say, from the work alone, that something inherited, or something in the genes
(of a person, animal, plant, tumour or microbe), makes the difference?

| value | when |
|---|---|
| `yes` | the step is conveyed in any words, everyday ones included: "we only breed from the ones that never got sick" |
| `no` | only the product, the activity or a label appears |
| `unclear` | a genetic reading is possible but another is as good |

Conventional selection and breeding count in full: the work must convey that parents or strains are *chosen* or *crossed* so
that a trait is *passed on*. A wrong explanation still counts as `yes`; note that it is wrong.

### 2. `genetic_terminology`
Which words does the work attach to the application? Give the highest value that applies, and list the words.

| value | words |
|---|---|
| `genetic_term` | gene, genetic, DNA, chromosome, genome, mutation, heredity, hereditary, inherited (in the biological sense), genetically modified, recombinant |
| `breeding_term` | breed, crossbreed, hybrid, strain, pedigree, bloodline, selected stock |
| `abbreviation_only` | a technical label alone: HER2, BRCA, HLA, PKU, PCR |
| `none` | none of these |
| `unclear` | the words cannot be made out, or their sense is uncertain |

The order is only a rule for choosing one value. It is not a scale of quality.

### 3. `genetics_attribution`
Does the work credit the application to geneticists, genetic research or an institution specialising in genetics?

| value | when |
|---|---|
| `yes` | a geneticist, genetic counsellor, genetics laboratory, department or company, or "genetic research" is credited |
| `related_only` | only others are shown to make, provide or explain it: doctor, police laboratory, breeder, brewer, drug company |
| `none` | nobody is credited (a quotation with no speaker or source, in the examples) |
| `unclear` | the speciality cannot be told |

The credit must concern the application. A geneticist elsewhere in the story does not count.

### When the evidence cannot answer
`no` and `none` mean that the relevant scenes or dialogue were examined and nothing was found. With only a synopsis or other partial
source, write `not_determinable`. A synopsis can support a positive value, never a negative one.

## Why they are separate

| what the work gives | mechanism | terminology | attribution |
|---|---|---|---|
| "Keep the ewes from the ram whose lambs never sicken." | `yes` | `none` | `none` |
| "The DNA is a match," says the police laboratory. | `no` | `genetic_term` | `related_only` |
| "She's HER2-positive." | `no` | `abbreviation_only` | `none` |
| "The genetics institute sent the new vaccine." | `no` | `genetic_term` | `yes` |
| "You carry the same faulty gene as your mother," says the genetic counsellor. | `yes` | `genetic_term` | `yes` |

The fourth case shows a consequence: naming a genetics institution usually also gives a genetic term. The two are still coded
from their own definitions.

## General borderline cases

- **Abbreviations.** HER2, BRCA or HLA identifies the application and nothing more. With an explanation ("the BRCA gene, which
  runs in your family") the other values are coded from the explanation.
- **DNA** is an abbreviation, but the public knows it as a word of genetics, so it is a `genetic_term`. Alone it does not convey
  a mechanism: "we found his DNA" is `no`; "half of a child's DNA comes from the father" is `yes`.
- **"It runs in the family."** Mechanism `yes` if it means biological inheritance and bears on the application; terminology
  `none`. If it could mean habit or bad luck, mechanism `unclear`.
- **"Match", "compatible".** Without the kind of match, all three stay at `no`, `none`, `none`, unless something else is said.
- **Images.** A double helix, a chromosome plate or a gel with no words is not a term, and alone does not convey the mechanism.
  Describe it in the notes.
- **"Mutant" or "strain" as an insult or a figure of speech** does not count.
- **Tumours and microbes.** The mechanism need not be inherited by people. A gene change in a tumour or the genome of a
  bacterium is enough.
- **False heredity.** If a character claims a trait is hereditary to justify an act, mechanism is `yes` (the work conveys the claimed
  step); note `asserted_heredity`.

Examples for each pilot and benchmark application are in `examples.csv`.

## Relation to the addendum

These variables replace `explicit_recognition` and `not_recognition` in the addendum for coding. That single criterion mixed
mechanism and terminology: for police DNA, for instance, it accepted the word "DNA" alone. The other layers
(product, activity, biological process, genetic contribution) still hold.

Report the three variables separately. Do not add them into a score.

## Lager

| specification | year | eligible at 0 / 5 / 10 / 20 years | use |
|---|---|---|---|
| `first_use` | 1883 | not a widespread date | first commercial use of an isolated strain |
| `historical_1900` | 1900 | 1900 / 1905 / 1910 / 1920 | **operational benchmark for widespread lager consumption** |
| `frozen_2015` | 2015 | 2015 / 2020 / 2025 / 2035 | original conservative specification, kept and reported |

State with every result that uses 1900: *"Lager was widespread in the United States by 1900. That most of it was brewed with
selected, maintained strains is inferred, not shown."* Drinking lager is the product only; it is not recognition of any kind.

**Cancer:** inherited susceptibility (`EG-TEST-08`) and tumour profiling (`EG-TREA-05`) are always coded and reported apart.
