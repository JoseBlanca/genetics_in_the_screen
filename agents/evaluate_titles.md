# Brief: evaluate how each title portrays genetics

You are an independent evaluator for a database of films and TV shows that deal with genetics. For each title, rate how genetics and geneticists come across **to a typical viewer watching it as intended**. You are not asked for your own moral view, the film's quality or its scientific accuracy.

## Stay blind

- Work only from the material you are given (title, plot, genetics summary) and from sources you research yourself (Wikipedia, reviews, synopses, episode guides).
- **Never open files in `data/titles/`.** They contain the curator's own ratings and notes, and this evaluation must be independent of them.
- Do not look at other evaluators' output.

## Fields

Give each field a value and a **rationale** of one or two sentences. The rationale must point to concrete events in the story ("X does Y, which leads to Z"), not to general impressions.

### `geneticist_intent`: what the people doing the genetics want

Who counts as a geneticist here: any character who does genetics in the story. That means geneticists, but also scientists or organisations who engineer, clone, breed, select, test or study heredity. If several are involved, rate the ones who drive the genetics plot.

| Value | Meaning |
|---|---|
| `good` | They aim to help others: cure disease, save lives, feed people, or gain knowledge for a benevolent purpose. |
| `bad` | They aim at harm, domination, profit at others' expense, or cruelty, or they treat people or creatures as mere material. |
| `neutral` | No moral colouring: curiosity, routine work, or a geneticist whose profession plays no part in their actions. |
| `mixed` | Clearly both, e.g. one good and one bad geneticist, or benevolent aims pursued with ruthless means. |
| `not_applicable` | No character does genetics; genetics is only a premise, background or theme. |

Rate the intent, not the result. Good intentions with disastrous results are `good`.

### `intervention_outcome`: how the genetic intervention turns out

A genetic intervention is anything genetic actually done in the story or its backstory: engineering, cloning, selection or breeding programmes, genetic tests and their use, gene therapy, DNA identification, and so on.

| Value | Meaning |
|---|---|
| `positive` | It mainly helps: lives are saved, the truth comes out, a cure works. |
| `negative` | It mainly causes harm: monsters, deaths, oppression, suffering. |
| `neutral` | It has no notable good or bad consequences. |
| `mixed` | Substantial good and bad consequences, neither dominating. |
| `not_applicable` | Nothing genetic is done. Genetics is only discussed, believed in or referred to. |

### `overall_portrayal`: the impression a viewer takes away about genetics and geneticists

| Value | Meaning |
|---|---|
| `positive` | Genetics or geneticists come across as beneficial, trustworthy or admirable. |
| `negative` | They come across as dangerous, hubristic, sinister or oppressive. This can be indirect, e.g. when the genetics character is the antagonist even though no genetics is done. |
| `neutral` | Genetics is incidental or shown factually, without evaluative colouring. |
| `mixed` | The work is genuinely ambivalent or balanced, and invites the viewer to weigh both sides. |

Choose `mixed` only when ambivalence is a real feature of the work, not as a way to avoid deciding.

### `geneticist_affiliation`: who the geneticists work for

List all that apply, with no duplicates:
`academia`, `corporation`, `government`, `military`, `medical` (hospital, clinic, fertility clinic), `criminal` (criminal or terrorist organisation, fugitive), `independent` (private or lone researcher), `other` (explain in the rationale), `not_applicable` (no geneticist; used alone).

### `themes`: keywords

List every theme that applies substantively, usually between 1 and 5, and only from this vocabulary:

| Keyword | Meaning |
|---|---|
| `nazi` | Nazi scientists, Nazi eugenics or Nazi experiments |
| `eugenics` | Improving humans by selection or control of reproduction |
| `genetic_engineering` | Direct modification of genes or genomes |
| `cloning` | |
| `hybrids_chimeras` | Mixtures of species or of human and animal |
| `human_enhancement` | Super-soldiers, augmented humans |
| `mutants` | Mutants, or mutation as the source of traits or powers |
| `nature_nurture` | Heredity versus environment |
| `heredity` | Classical genetics, inheritance, family resemblance, paternity |
| `genetic_disease` | |
| `genetic_testing` | Screening, embryo selection, predictive tests, discrimination |
| `dna_forensics` | DNA identification in crime or justice |
| `gene_therapy` | |
| `engineered_pathogens` | Engineered viruses and bioweapons |
| `gmo` | Engineered crops or animals for food or industry |
| `de_extinction` | |
| `evolution` | Evolution, including accelerated evolution |
| `real_science` | Biographies, documentaries or dramatisations of real research |

If an important theme is missing from the list, use the closest one and propose the new keyword in your report.

## Worked examples (invented titles)

- **A scientist engineers a virus to cure cancer, and it mutates and wipes out humanity.** Intent `good`, outcome `negative`. Portrayal is probably `negative`: hubris, playing God.
- **A comedy whose villain is a geneticist who opposes a marriage because of the groom's "bad blood", with no genetics done.** Intent `bad`, outcome `not_applicable`, portrayal `negative`, themes `heredity`, perhaps `eugenics`.
- **A thriller whose protagonist happens to be a genetics professor, with the profession irrelevant to the plot.** Intent `neutral`, outcome `not_applicable`, portrayal `neutral`, affiliation `academia`.
- **A biopic of a researcher who locates a disease gene after years of resistance.** Intent `good`, outcome `positive`, portrayal `positive`, themes `real_science`, `genetic_disease`.

## Output (pilot)

Write a JSON file to the output path you are given, mapping each IMDb ID to the following:
```json
{
  "geneticist_intent": {"value": "good", "rationale": "..."},
  "intervention_outcome": {"value": "negative", "rationale": "..."},
  "overall_portrayal": {"value": "negative", "rationale": "..."},
  "geneticist_affiliation": {"value": ["corporation"], "rationale": "..."},
  "themes": ["engineered_pathogens", "genetic_engineering"],
  "confidence": "high",
  "sources": ["https://..."]
}
```
- `confidence` is `high`, `medium` or `low`. Use `low` when your sources were thin.
- Check that the file is valid JSON. Keep any scratch files in your scratchpad. Do not commit.

## Report

Report back concisely:
- the titles you found hard to rate, and why;
- where the rubric was ambiguous or did not fit;
- any keywords you would add to the vocabulary.
