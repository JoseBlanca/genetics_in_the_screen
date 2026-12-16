# Tags comparison: /Users/jose/analyses/film_and_genetics/agents/codification/trials/tags/scripts_scratch/fixtures/round

Files: A1 5, A2 5, B1 5, B2 5; works: 5.

## Validation

- `A1/tt5.tags.json`: null at $.doubts; tag 'twins' missing; tag 'pets' has value 'maybe' (not yes/no); tag 'anthology' is not coded by hand; evidence given for no tag 'aliens'; 'doubts' is not a list of strings
- `A2/tt5.tags.json`: imdb_id 'tt9' does not match file name 'tt5'
- `B1/tt5.tags.json`: not valid JSON: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
- `B2/tt5.tags.json`: tag 'cloning' given more than once; 44 tags missing (eugenics, genetic_engineering, human_enhancement, mutants, nature_nurture, ...)

## Pooled alpha (all tags, cells = work x tag)

| | within A | within B | across |
|---|---|---|---|
| all tags | 0.663 (0.991) | 0.745 (0.989) | 0.782 (0.992) |
| without few-yes tags | undefined (undefined) | undefined (undefined) | undefined (undefined) |

Alpha (percent agreement). Few-yes: fewer than 3 works with a yes from any coder.

## Per tag: theme

| tag | how | within A | within B | across | yes A1/A2/B1/B2 | works with yes | flag |
|---|---|---|---|---|---|---|---|
| eugenics | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| genetic_engineering | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| cloning | derived | 0.571 (0.800) | 0.533 (0.750) | 0.786 (0.900) | 2/1/2/1 | 2 | few yes |
| human_enhancement | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| mutants | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| nature_nurture | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| hereditary_disease | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| predictive_testing | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| donor_conception | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| genetic_discrimination | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| dna_identification | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| gene_therapy | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| engineered_pathogens | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| evolution | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| human_experimentation | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| animal_experimentation | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| nazi | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| engineered_creatures | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| heredity | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| bioweapon | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| pandemic | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| gmo | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| real_science | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |

## Per tag: content

| tag | how | within A | within B | across | yes A1/A2/B1/B2 | works with yes | flag |
|---|---|---|---|---|---|---|---|
| aliens | coded | 0.571 (0.800) | 1.000 (1.000) | 0.778 (0.875) | 2/1/2/2 | 2 | few yes |
| apes | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| pets | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| farm_animals | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| wild_animals | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| insects_spiders | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| dinosaurs | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| plants | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| zombies | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| vampires_werewolves | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| military | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| investigators | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| evil_corporation | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| pregnancy_babies | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| robots_cyborgs_ai | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| twins | coded | undefined (1.000) | 0.000 (0.750) | 0.067 (0.875) | 0/0/1/0 | 1 | few yes |
| outer_space | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| post_apocalyptic | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| courtroom | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| escape | coded | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| dystopia | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |
| based_on_true_story | derived | undefined (1.000) | undefined (1.000) | undefined (1.000) | 0/0/0/0 | 0 | few yes |

## Calibration of the derived tags

Works without a derived file: tt1, tt2, tt3, tt4, tt5

| tag | derived yes | majority yes | vs majority (pct, alpha, ties) | A1 | A2 | B1 | B2 |
|---|---|---|---|---|---|---|---|
| eugenics | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| genetic_engineering | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| cloning | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| human_enhancement | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| mutants | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| nature_nurture | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| hereditary_disease | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| predictive_testing | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| donor_conception | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| genetic_discrimination | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| dna_identification | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| gene_therapy | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| engineered_pathogens | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| evolution | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| human_experimentation | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| animal_experimentation | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| dystopia | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |
| based_on_true_story | 0 | 0 | undefined, undefined, 0 | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) | undefined (+0/-0) |

Per coder: percent agreement with the derived value (+derived yes where the coder says no / -derived no where the coder says yes).

### Derived value against the majority (disagreements and ties)

None.

## Disagreeing cells (coders not unanimous)

| work | tag | A1 | A2 | B1 | B2 |
|---|---|---|---|---|---|
| tt1 | aliens | yes | no | yes | yes |
| tt2 | twins | no | no | yes | no |
| tt3 | cloning | yes | no | yes | no |
