# Supplement to clarification 02: final rules for coding recognition of genetics

Dated 2026-12-31. It records the curator's decisions on the points left open. Read it together with `../clarification_02/README.md`;
**where the two differ, this file holds.** Clarification 02 and all earlier files are unchanged. Examples are invented. No film
frequency or empirical result was consulted, and no coding was started.

## 1. Mechanism: when to use each value

| value | when |
|---|---|
| `yes` | the work conveys the genetic step, in any words |
| `no` | the relevant scenes or dialogue were examined and the step is not conveyed. **A work that simply does not explain is `no`**, even if it names a gene, a strain, a cross or a process |
| `unclear` | the work says something about the step, and the evidence supports two readings |
| `not_determinable` | the source is too incomplete to tell, for example only a synopsis |

- **A word never establishes the mechanism by itself.** "It is a genetic disease" and "we sequenced its genome" are `no`.
- **Microbial manufacture.** "Insulin is made by bacteria", with nothing more, is mechanism `no` and terminology `none`. The process is
  identified; its genetic basis is not. The application is present if its own inclusion rule is met, and attribution is coded
  independently. "Bacteria carrying the human gene make it" is `yes`.
- **A cross or a kept strain with no reason given is `no`.** This replaces the last sentence of section 1 of clarification 02.
- Genuinely ambiguous: "We are testing the whole family for a match" (relatives because they inherit alike, or because they are willing);
  "They changed the bacteria, and now the bacteria make insulin" (what they inherit, or how they are grown).

The same distinction holds for terminology and attribution: absent is `none`; two readings, or words that cannot be made out, is `unclear`; too little source is
`not_determinable`.

## 2. Terminology: words added

| word | rule |
|---|---|
| RNA (also mRNA) | `genetic_term` in a relevant biological context |
| CRISPR | `genetic_term` |
| Mendel, Mendelian | `genetic_term` when it refers to inheritance or genetics; a surname does not count |
| bioengineered, bioengineering | not enough for terminology or mechanism. Code from the other words, and record it with the tag `[bioengineered]` |
| HLA, HER2, BRCA and similar identifiers | `abbreviation_only` when given without explanation, as before |

Any other unlisted word keeps the tag `[unlisted]`.

**Record every qualifying word** in `terms_quoted`, not only the one that decides the value. The measures below need them.

## 3. Titles

- **"Geneticist" counts twice,** as terminology and as attribution, when the title is used where the application appears and the person is credited with it.
  A title given only in another scene supports attribution alone.
- The tag `[title]` marks a genetic or breeding word that is **part of the name of a profession or institution**: geneticist, breeder, Forensic Genetics
  Laboratory, DNA laboratory. "Genetic research" and "she studies the genes of maize" describe an activity and are not tagged.
- **"DNA laboratory", "DNA expert" and similar** are `related_only`. Quote them in `attribution_quoted` with the tag `[dna_title]`. The word DNA is still a
  `genetic_term`, with `[title]`. A laboratory explicitly identified as forensic genetics is `yes`.

## 4. What to report

**Terminology, three measures,** each over the works where the application is present and terminology could be coded:

| measure | a work counts if |
|---|---|
| explicit genetic terminology | at least one word is a genetic term |
| explicit breeding terminology | at least one word is a breeding term, **also when there is a genetic term too** |
| either (secondary, inclusive) | at least one of the two |

The first two can overlap, so they do not add up to the third. Take the second from `terms_quoted`, because the single value keeps only the first in order. Call the
third "genetic or breeding terminology", **never "explicit naming of genetics"**. Report `unclear` and `not_determinable` as counts beside each.

**Sensitivity analyses,** beside the main result:

| analysis | what changes |
|---|---|
| without titles (required) | genetic words tagged `[title]` do not count; every other qualifying word in the passage does |
| DNA titles as attribution | `related_only` with `[dna_title]` becomes `yes` |
| bioengineered | words tagged `[bioengineered]` count as genetic terms; the mechanism does not change |
| original English dialogue | only works whose dialogue is not translated, where the sample allows |

All but the last can be worked out from the tags. `examples.csv` gives their value for every example.

**Translation.** Record `dialogue_translated` (`yes`, `no`, `unknown`) for every work. In a translated subtitle, the translator may have
chosen "strain" or "breed".

## Change log

| what | clarification 02 | this supplement |
|---|---|---|
| step not explained | often `unclear` | `no` |
| `unclear` | also for hints and missing reasons | only for evidence with two readings |
| "made by bacteria" | `unclear` for now | `no` |
| RNA, CRISPR, Mendel | not ruled on | genetic terms, with the conditions above |
| bioengineered | not ruled on | not enough alone; tagged |
| `[title]` | also on descriptions of research | only on names of professions and institutions, "breeder" included |
| "DNA laboratory" | `related_only` | `related_only`, tagged `[dna_title]` |
| breeding terms | own value | own value, own measure and a secondary inclusive measure |
| words to record | words | every qualifying word |
| translated dialogue | mark the title | field `dialogue_translated` and a sensitivity analysis |
| examples | 52 | 62: 41 unchanged, 8 with changed coding, 3 with changed tags, 10 new |

### Examples whose coding changed

All eight changed in the mechanism, from `unclear` to `no`:

| example | text | reason |
|---|---|---|
| `EG-INDU-01b` | 'We sequenced the genome of your yeast, and it is ours,' says the laboratory | The genome is named; nothing says what inherited trait of the yeast matters |
| `EG-INDU-01c` | 'We have used the same strain since my grandfather' | The reason for keeping the strain is not given |
| `EG-TEST-01b` | 'The heel-prick test found a genetic disease' | A label alone does not communicate the mechanism |
| `EG-SURV-01c` | 'It is the same strain in all the patients' | The germ is classified; nothing says how, or that common descent is what counts |
| `EG-FOOD-01b` | 'I bred this cross,' says a woman known from an earlier scene as a geneticist | The cross is named; nothing says that traits are passed on |
| `EG-TREA-05n1` | A technician is seen reading a sequence from the tumour, and nobody says what the work is | The procedure is seen and never explained |
| `EG-FOOD-01n2` | 'She studies the genes of maize, and this seed is hers' | Her subject is named, not how the seed depends on it. 'Studies the genes' describes research and is not a title |
| `EG-SURV-01n2` | 'It is a new lineage of the bacterium' | The germ is classified; nothing is explained |

Of the nine `unclear` mechanisms of clarification 02, only `EG-TREA-03c` (testing the whole family) stays. Tag changes are in `changes.csv`.

Files: `examples.csv` (replaces the earlier example tables), `changes.csv`, `HANDOFF.md` (what R011 and R012 have to do), `CHECKSUMS.txt`.
