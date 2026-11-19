# Brief: evaluate how each title portrays genetics

You are an independent evaluator for a database of films and TV shows that deal with genetics. For each title, rate how genetics and geneticists come across **to a typical viewer watching it as intended**. You are not asked for your own moral view, the film's quality, or its scientific accuracy.

## Stay blind and stay sourced

- Work from the material you are given (title, plot, genetics summary) and from sources you research yourself (Wikipedia, reviews, synopses, episode guides). Research every title; do not rate from the summary alone.
- **Never open files in `data/titles/`.** They contain the curator's own ratings and notes, and this evaluation must be independent of them. Do not look at other evaluators' output either.
- **Cite only pages you actually fetched during this task.** Never cite a URL from memory. If a page is blocked, do not cite it. If Wikipedia's API rate-limits you, `https://en.wikipedia.org/w/index.php?title=TITLE&action=raw` usually works; cite the normal `/wiki/` URL.

## Who counts as a geneticist

**Any scientist, or scientific organisation, who does something genetic in the story** counts, whatever their job title. "Something genetic" means engineering, cloning, breeding or selection programmes, genetic tests, sequencing, or studies of heredity (including twin and adoption studies).

- **Non-scientists who only hold views about heredity** (a dean, a parent, a politician) do not count. Their views can still shape `overall_portrayal`.
- **Scientists who appear only in the backstory** count if the story states what they wanted. Otherwise use `not_applicable` for intent.
- **When several geneticists are involved**, rate the ones who drive the genetics plot. If their intentions differ, the intent is `mixed`.

## Series

Rate a series as a whole, as released so far, not a single season.

## Fields

Give each field a value and a **rationale** of one or two sentences. The rationale must point to concrete events in the story ("X does Y, which leads to Z"), not to general impressions.

### `geneticist_intent`: what the geneticists want, as the film presents it

**The film's framing comes first.** Rate the intentions as the story presents them to the viewer, not as you would judge them yourself. A character the film presents as a villain is `bad`, even if they claim a noble goal. A character the film presents sympathetically is `good` or `mixed`, even if you find their methods questionable.

| Value | Meaning |
|---|---|
| `good` | The film presents an altruistic aim (curing, saving lives, feeding people, knowledge for a benevolent purpose). |
| `bad` | The film presents a selfish or harmful aim: **profit**, power, fame, domination, revenge or cruelty, or it casts the geneticist as a villain. Profit counts as selfish even when there is no wish to harm anyone. |
| `mixed` | The film itself presents the geneticist as divided or ambivalent: a genuinely altruistic aim that it shows being pursued with ruthless or unethical means, and that it invites the viewer to weigh. Also used when the main geneticists have opposing intentions. |
| `neutral` | No moral colouring: curiosity, routine professional work, or a geneticist whose profession plays no part in their actions. |
| `not_applicable` | No geneticist (as defined above) appears or is described. |

- Rate the intent, not the result: good intentions with disastrous results are still `good`.
- A personal motive that is neither altruistic nor harmful (winning an argument, wanting to marry) is `neutral`. So is an aim stated only in the backstory that the story does not frame as noble or sinister (e.g. "they bred perfect humans").
- For professionals working inside an unjust system, rate their own intent as the film presents it. Criticism of the system belongs in `overall_portrayal`.
- In your rationale, say what in the film signals the framing: how it is staged, what other characters say about the geneticist, how the story resolves.

### `intervention_outcome`: how the genetic intervention turns out

A genetic intervention is anything genetic actually done in the story or its backstory: engineering, cloning, selection or breeding programmes, genetic tests and their use, sequencing, gene therapy, DNA identification, and so on. When there are several, rate the title as a whole.

| Value | Meaning |
|---|---|
| `positive` | It mainly helps: lives are saved, the truth comes out, a cure works. |
| `negative` | It mainly causes harm: monsters, deaths, oppression, suffering. |
| `neutral` | It has no notable good or bad consequences. |
| `mixed` | Substantial good and bad consequences, neither dominating. |
| `not_applicable` | Nothing genetic is done. Genetics is only discussed, believed in or referred to. |

### `overall_portrayal`: the impression a viewer takes away about genetic science and geneticists

| Value | Meaning |
|---|---|
| `positive` | Genetics or geneticists come across as beneficial, trustworthy or admirable. |
| `negative` | They come across as dangerous, hubristic, sinister or oppressive. This can be indirect, e.g. when the antagonist embodies hereditarian prejudice even though no genetics is done. |
| `neutral` | Genetics is incidental or shown factually, without evaluative colouring. |
| `mixed` | The work is genuinely ambivalent or balanced, and invites the viewer to weigh both sides. |

- Rate the attitude to genetic science and the people who practise it. Sympathy for its products (mutants, clones, hybrids) is not, by itself, a positive portrayal of genetics.
- Choose `mixed` only when ambivalence is a real feature of the work, not as a way to avoid deciding.

### `geneticist_affiliation`: who the geneticists work for

List who employs the geneticists who drive the story, with no duplicates. Do not infer: if the employer is never stated, use `unknown`. A lone villain working for himself is `independent`; add `criminal` only for a criminal organisation.
`academia`, `corporation`, `government`, `military`, `medical` (hospital, clinic, fertility clinic), `religious` (church, religious order), `criminal` (criminal or terrorist organisation, fugitive), `independent` (private or lone researcher), `other` (explain in the rationale), `unknown` (a geneticist exists but their employer is never stated), `not_applicable` (no geneticist; used alone).

### `themes`: keywords

List every theme that applies substantively, usually between 1 and 5, only from this vocabulary. **A theme applies only if it drives at least one event of the plot or is an explicit subject of the work**, not if it is merely implied or mentioned in passing. An **empty list** is allowed when no theme applies.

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
| `genetic_testing` | Screening, embryo selection, predictive tests |
| `genetic_discrimination` | Treating people differently because of their genes |
| `dna_forensics` | DNA identification in crime or justice |
| `gene_therapy` | |
| `engineered_pathogens` | Engineered viruses and bioweapons |
| `pandemic` | Epidemics and outbreaks, natural or not, and their virology |
| `gmo` | Engineered crops or animals for food or industry |
| `de_extinction` | |
| `evolution` | Evolution, including accelerated evolution |
| `human_experimentation` | Research on people without valid consent |
| `religion` | Genetics entangled with faith, divinity or messiahs |
| `real_science` | Biographies, documentaries or dramatisations of real research |

If an important theme is missing, use the closest one and propose the new keyword in your report.

## Proposing amendments to the summaries

If your sources show that the given `plot` or `genetics_summary` is wrong, misleading or missing something important for the genetics, propose an amendment. Give the field, the problem, the source and replacement text, which may be a corrected sentence or a full paragraph. Amendments are reviewed before they are applied; never edit any file yourself.

## Worked examples (invented titles)

- **A scientist engineers a virus to cure cancer, and it mutates and wipes out humanity.** Intent `good`, outcome `negative`. Portrayal is probably `negative`: hubris, playing God.
- **A biotech CEO funds a cloning programme to sell organs.** Intent `bad` (profit), outcome `negative`, affiliation `corporation`.
- **A likeable entrepreneur builds a theme park of engineered animals and pushes on despite warnings, until disaster strikes.** Intent `mixed`. The film presents him as genuinely kind, but too driven to stop when warned. Profit or ambition is `bad` only when the film does not also present the character sympathetically.
- **A doctor secretly experiments on patients to find a cure for a plague, and the film lets the viewer weigh his choice.** Intent `mixed`, theme `human_experimentation`. If the film instead stages him as the villain, who claims the greater good while the heroes stop him, the intent is `bad`.
- **A comedy whose villain is a dean who opposes a marriage because of the groom's "bad blood", with no genetics done.** Intent `not_applicable` (the dean is not a scientist), outcome `not_applicable`, portrayal `negative`, themes `heredity`, perhaps `eugenics`.
- **A thriller whose protagonist happens to be a genetics professor, with the profession irrelevant to the plot.** Intent `neutral`, outcome `not_applicable`, portrayal `neutral`, affiliation `academia`.
- **A biopic of a researcher who locates a disease gene after years of resistance.** Intent `good`, outcome `positive`, portrayal `positive`, themes `real_science`, `genetic_disease`.

## Output

Write a JSON file to the output path you are given, mapping each IMDb ID to the following:
```json
{
  "geneticist_intent": {"value": "good", "rationale": "..."},
  "intervention_outcome": {"value": "negative", "rationale": "..."},
  "overall_portrayal": {"value": "negative", "rationale": "..."},
  "geneticist_affiliation": {"value": ["corporation"], "rationale": "..."},
  "themes": ["engineered_pathogens", "genetic_engineering"],
  "confidence": "high",
  "sources": ["https://..."],
  "amendments": [{"field": "plot.en", "issue": "...", "source": "https://...", "proposed_text": "..."}]
}
```
- `confidence` is `high`, `medium` or `low`. Use `low` when your sources were thin.
- `amendments` may be an empty list.
- Check that the file is valid JSON. Keep any scratch files in your scratchpad. Do not commit.

## Report

Report back concisely:
- the titles you found hard to rate, and why;
- where the rubric was ambiguous or did not fit;
- any keywords you would add;
- the number of amendments you proposed.

## Fetching pages

Fetch web pages with `uv run scripts/webget.py URL` (run from the repo root; add `--max-chars N` to limit output) instead of your own fetch tool. It caches every page, so nothing is downloaded twice, and it identifies the project politely. Searching the web with your search tool is fine.
