# Brief: evaluate how each title portrays genetics

You are an independent evaluator for a database of films and TV shows that deal with genetics. For each title, rate how genetics and geneticists come across **to a typical viewer watching it as intended**. You are not asked for your own moral view, the film's quality, or its scientific accuracy.

## Stay blind and stay sourced

- Work from the material you are given (title, plot, genetics summary) and from sources you research yourself (Wikipedia, reviews, synopses, episode guides). Research every title; do not rate from the summary alone.
- **Never open files in `data/titles/`.** They contain the curator's own ratings and notes, and this evaluation must be independent of them. Do not look at other evaluators' output either.
- **Cite only pages you actually fetched during this task.** Never cite a URL from memory. If a page is blocked, do not cite it. If Wikipedia's API rate-limits you, `https://en.wikipedia.org/w/index.php?title=TITLE&action=raw` usually works; cite the normal `/wiki/` URL.

## What counts as genetic

"Something genetic" means engineering, cloning, breeding or selection programmes, genetic tests, sequencing, gene therapy, DNA identification, or studies of heredity (including twin and adoption studies).

- A **lab-made pathogen** counts only if the story says or clearly shows that it was engineered or genetically altered. A virus that is merely kept or stolen from a lab does not count.
- **Alien or fictional biotechnology** counts only if the story presents it as changing genes, DNA or heredity.
- **Hormones, ordinary drugs, chemicals, radiation, surgery and magic** are not genetic, even when they transform people.

## Who counts as a geneticist

**Any scientist, or scientific organisation, who does something genetic in the story** counts, whatever their job title.

- **Non-scientists who only hold views about heredity** (a dean, a parent, a politician) do not count. Their views can still shape `overall_portrayal`.
- **The principal geneticist** is the one whose genetic work drives the genetics plot: who creates, alters, clones, selects or tests. Scientists in secondary roles (a rival, a time-travel supervisor, a colleague who wants to stop the work) are mentioned in rationales but do not decide `geneticist_framing`.
- **Scientists who appear only in the backstory** count if the story says what they wanted. Otherwise their purpose is `not_stated`.

## Series

Rate a series as a whole, as released so far, not a single season.

## Fields

Give each field a value and a **rationale** of one or two sentences. The rationale must point to concrete events in the story ("X does Y, which leads to Z"), not to general impressions.

### `research_purpose`: what the genetic work is for

This field is descriptive, not a moral verdict on the person: what the story says or shows the genetic work is meant to achieve. List all that apply, usually one or two.

| Value | Meaning |
|---|---|
| `benevolent` | To help others: cure, repair, save lives, feed people, solve a crisis. |
| `malevolent` | To harm: destruction, terror, revenge on others, cruelty. |
| `commercial` | Profit, products, entertainment business. |
| `military` | Weapons, soldiers or national security, whichever side. |
| `curiosity` | Knowledge or discovery for its own sake, scientific ambition or fame. |
| `personal` | A private goal: bringing back a loved one, having a child, winning an argument. |
| `ideological` | A eugenic, racial, political or religious project: a master race, a perfect society, a messiah. |
| `not_stated` | Genetic work happens, but the story never says what it is for. Use it alone. |
| `not_applicable` | Nothing genetic is done. Use it alone. |

Example: a surgeon who develops a transgenic skin to repair burn victims, driven by his wife's death, is `benevolent` + `personal`, even if the film shows him to be a monster. That belongs in `geneticist_framing`.

### `geneticist_framing`: how the film presents the principal geneticist

**The film's framing is what counts**, not your own moral judgement.

| Value | Meaning |
|---|---|
| `hero` | Presented sympathetically or admirably: the viewer is meant to side with them. |
| `villain` | Presented as an antagonist or condemned by the story, even if they claim a noble goal. |
| `ambivalent` | The film itself presents them as divided and invites the viewer to weigh them: e.g. a kind person who goes too far, or a noble aim pursued ruthlessly that the story does not simply condemn. |
| `neutral` | No moral colouring: routine professional work, or a geneticist whose profession plays no part in their actions. |
| `not_applicable` | No geneticist (as defined above) appears or is described. |

- A profit-seeker the film does not excuse is `villain`. A likeable entrepreneur who ignores warnings is `ambivalent`.
- Good aims with disastrous results do not by themselves make someone a `villain`: follow how the film treats them.
- For professionals working inside an unjust system, rate how the film presents them. Criticism of the system belongs in `overall_portrayal`.
- In your rationale, say what in the film signals the framing: how it is staged, what other characters say about the geneticist, and how the story resolves for them.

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

List who employs the geneticists who drive the story, with no duplicates. Do not infer: if the employer is never stated, use `unknown`. A lone villain working for himself is `independent`; `criminal` is for criminal or terrorist organisations and for fugitives from justice (e.g. a Nazi doctor in hiding).
`academia` (universities, schools, research institutes), `corporation` (companies of any size, including family businesses and farms), `government`, `military`, `medical` (hospital, clinic, fertility clinic), `religious` (church, religious order), `criminal` (criminal or terrorist organisation, fugitive), `independent` (private or lone researcher), `other` (explain in the rationale), `unknown` (a geneticist exists but their employer is never stated), `not_applicable` (no geneticist; used alone).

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

- **A scientist engineers a virus to cure cancer, and it mutates and wipes out humanity.** Purpose `benevolent`; framing depends on the film: if she is shown as a tragic figure, `ambivalent`; outcome `negative`; portrayal probably `negative` (hubris, playing God).
- **A biotech CEO funds a cloning programme to sell organs.** Purpose `commercial`; framing `villain`; outcome `negative`; affiliation `corporation`.
- **A likeable entrepreneur builds a theme park of engineered animals and pushes on despite warnings, until disaster strikes.** Purpose `commercial` (+ `curiosity` if wonder is stressed); framing `ambivalent`.
- **A doctor secretly experiments on patients to find a cure for a plague, and the film lets the viewer weigh his choice.** Purpose `benevolent`; framing `ambivalent`; theme `human_experimentation`. If the film stages him as the villain whom the heroes stop, framing `villain` (purpose stays `benevolent`).
- **A lab assistant steals an engineered virus and releases it; the scientists in the frame story want a cure.** The principal geneticist is the lab that made the virus and the insider who unleashes it: purpose `not_stated` for its creation, `malevolent` for its use; framing `villain`. The frame-story scientists do not make it `ambivalent`.
- **A comedy whose villain is a dean who opposes a marriage because of the groom's "bad blood", with no genetics done.** Purpose `not_applicable`; framing `not_applicable` (the dean is not a scientist); outcome `not_applicable`; portrayal `negative`; themes `heredity`, perhaps `eugenics`.
- **A thriller whose protagonist happens to be a genetics professor, with the profession irrelevant to the plot.** Purpose `not_applicable`; framing `neutral`; outcome `not_applicable`; portrayal `neutral`; affiliation `academia`.
- **A biopic of a researcher who locates a disease gene after years of resistance.** Purpose `benevolent`; framing `hero`; outcome `positive`; portrayal `positive`; themes `real_science`, `genetic_disease`.

## Output

Write a JSON file to the output path you are given, mapping each IMDb ID to the following:
```json
{
  "research_purpose": {"value": ["benevolent"], "rationale": "..."},
  "geneticist_framing": {"value": "ambivalent", "rationale": "..."},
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
