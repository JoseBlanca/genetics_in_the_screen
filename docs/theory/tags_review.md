# Tags review (2026-12-16)

The curator's review of the tag vocabulary, group by group. Sources: the rubric's 28 genetics
themes (`docs/agent_docs/evaluate_titles.md`, used on the site for 1,937 titles, AI-tagged, not reviewed),
the draft content and audience tags (`runs/archive/tags_vocabulary_draft.md`), genre from Wikidata.
The decisions are recorded in `pipeline_spec.md` §4 and `docs/rulings.md`.

## Principles

1. **One vocabulary in four groups:** genetics themes · content · audience and format · genre
   (Wikidata, untouched). Each tag in one group only.
2. **Derived where possible.** A tag another pass, or the site's metadata, records is derived from
   it; tags therefore exist in full for the fully coded titles, which is enough ("we already have
   plenty of works").
3. **A floor of about 30 titles:** tags that would apply to fewer works are dropped or merged,
   except `nazi` and `real_science`, kept for their importance.
4. A content tag applies only if the element is **central** to the story, not just mentioned.

## Genetics themes (23)

| Theme | Meaning | Obtained |
|---|---|---|
| `nazi` | Nazi scientists, Nazi eugenics or Nazi experiments (closely related to eugenics; kept although rare) | coded |
| `eugenics` | improving humans by selection or control of reproduction, with or without technology (a mate refused so as not to pass on a parent's traits; a birth banned for what the child would inherit) | derived (facts: selection for a population, `by_heredity` eugenic acts) |
| `genetic_engineering` | direct modification of genes or genomes, synthetic organisms | derived (technique) |
| `cloning` | cloning, including bringing back a lost kind | derived (technique) |
| `engineered_creatures` | animals or creatures made or modified genetically, hybrids and chimeras included (replaces `hybrids_chimeras` and the draft's `monsters`) | coded |
| `human_enhancement` | engineered or augmented people, super-soldiers | derived |
| `mutants` | mutants, or mutation as the source of traits or powers, including accidental or undesigned genetic change | derived |
| `nature_nurture` | heredity against environment | derived (an AC-H1 entry) |
| `heredity` | classical inheritance, family resemblance, paternity | coded |
| `hereditary_disease` | a disease or condition the work presents as inherited or genetic, named as a disease or not (most genetic diseases are inherited, and works seldom tell them apart); may go with `heredity` (renames `genetic_disease`) | derived (trait) |
| `predictive_testing` | genes read to predict or select: screening, embryo selection, predictive tests; not identification (replaces `genetic_testing`) | derived |
| `donor_conception` | sperm, egg or embryo donation: donor-conceived children, their donors, the search between them | derived |
| `genetic_discrimination` | treating people differently because of their genes | derived |
| `dna_identification` | identifying a person by DNA: forensics, paternity, relatives, remains | derived |
| `gene_therapy` | | derived |
| `engineered_pathogens` | engineered or man-made viruses and other pathogens | derived |
| `bioweapon` | a pathogen or organism, a made creature included, used or built to be used as a weapon | coded |
| `pandemic` | epidemics and outbreaks, natural or not | coded |
| `gmo` | engineered crops, animals or organisms for food, farming, industry or the environment (seeds engineered to absorb toxins) | coded |
| `evolution` | evolution, including accelerated evolution | derived |
| `human_experimentation` | research on people without valid consent, or that harms them; the work need not condemn it | derived (facts: an `experimental` act on a person) |
| `animal_experimentation` | experiments on animals; the work need not condemn them | derived (facts: the same, with animals) |
| `real_science` | biographies, documentaries or dramatisations of real research (kept apart from `based_on_true_story`: the portrayal is expected to differ, and a true story need not be about the science) | coded |

Dropped: `religion`, `regeneration`, `de_extinction` (covered by `cloning`). Moved to content:
`zombies`, `post_apocalyptic`.

## Content (22)

| Group | Tags |
|---|---|
| creatures | `aliens` · `apes` (special in bioethics) · `pets` (real dogs and cats; not a creature adopted as one) · `farm_animals` · `wild_animals` (merges bats and birds, sharks and sea creatures, reptiles) · `insects_spiders` · `dinosaurs` · `plants` (engineered or monstrous plants, crops) · `zombies` · `vampires_werewolves` |
| people and institutions | `military` (the military as an actor that drives the plot) · `investigators` (detectives, police, journalists, forensic teams) · `evil_corporation` · `pregnancy_babies` · `robots_cyborgs_ai` (robots, cyborgs, artificial intelligence; renames `robots_ai`) · `twins` (natural twins, triplets or quadruplets; not clone doubles) |
| settings and plot devices | `outer_space` · `post_apocalyptic` · `courtroom` · `dystopia` (an oppressive society in any period, future, present or alternative past; renames `dystopian_future`; derived: facts) · `based_on_true_story` (derived: facts `based_on_real_events`) · `escape` (a made creature or organism escapes containment, from a lab or anywhere else; renames `lab_escape`; very relevant) |

Dropped: `monsters`, `children_teens`, `superpowers` (genre `superhero` and the themes cover it),
`isolated_location`, `time_travel`, `romance`.

## Audience and format (7)

| Tag | Obtained |
|---|---|
| `silent`, `short`, `tv_film`, `miniseries` | derived from the site's metadata (year and sound, runtime, title type) |
| `animated`, `anime` | derived from Wikidata's genre `animation`; `anime` when Japanese, kept apart because Western and Eastern works often treat technology differently |
| `anthology` | derived from the facts (`coding_basis`) |
Dropped: `adult_content`; after the tags trial (2026-12-16), `children_family` and `teen` (no
reliable source: the facts' `audience` misfires and the dossiers rarely state it) and `b_movie` (the
dossiers rarely give a budget; budget information may be sought elsewhere later).

## Coded tags (the tag sheet)

Only what nothing records is coded from the dossier: `nazi`, `engineered_creatures`, `heredity`,
`bioweapon`, `pandemic`, `gmo`, `real_science`; the content tags except the two derived.
Each derived tag is checked once against the same tag coded by hand (`pipeline_spec.md` §4).

## After the tags trial (2026-12-16; `runs/codification/trials/tags/round1/report.md`)

Hand coding reliable (pooled α 0.91 across the sheets). Curator's decisions: `nature_nurture` stays
derived from the AC-H1 entries, even where coders do not tag it (*La Bête Humaine*, *Lilo &
Stitch*, *One Piece*, *The Marching Band* confirmed); `eugenics` includes eugenics without
technology; `mutants` includes accidental or undesigned change; `twins` only natural (triplets
and quadruplets included); `pets` only real dogs and cats; Stitch is a `bioweapon` that escapes;
the renames and drops above.
