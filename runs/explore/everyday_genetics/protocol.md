# R010 protocol: established applications of genetics

Version 1.1. Version 1.0 was written on 2026-12-31 before any evidence search (kept in
`work/protocol_v1.0.md`, checksum and UTC time in `work/protocol_v1.0.sha256`). Later changes are listed in the
"Amendments" section at the end, with the date, the reason and what had been seen by then.

## 1. Question and unit

Which applications of genetics were in established, real use, where, and since when?

The unit is an **application**: one specific use of genetics, in a defined setting (who does it, on
what), population (people, animals, crops or products reached) and era (from first routine use to
its end, or `ongoing`). The same technique in two settings is two applications (DNA profiling by
police; DNA testing of paternity). Two techniques that serve the same use in different eras are
split only when the genetic contribution changes in kind (metabolite and DNA tests, for example).

## 2. Blinding

Until `handoff.csv` is frozen the reviewer does not open film entries, codings, results, the
manuscript, the handoff document of the film project, the other requests (R011 included), or any
source on genetics in cinema. No search combines genetics with film, television or fiction.
Exposure that happened before this protocol is recorded in `README.md`.

## 3. Eligibility: all three are required

**E1. Genetic contribution.** A step of the application can be named that would fail or change
without inherited variation or genetic information. Each application gets one mechanism class:

| class | the step |
|---|---|
| `selection` | choosing, crossing or maintaining organisms or strains for heritable characters |
| `reading` | reading DNA, RNA or a genetic marker (blood-cell or tissue antigens included) |
| `engineering` | making or changing a product with recombinant DNA |
| `inherited_phenotype` | finding or acting on an inherited condition through its phenotype, a metabolite or a pedigree |

Not enough: mere use of a living organism, a DNA-free biochemical method on a non-inherited trait,
or a general "biotechnology" label. If heredity was the *stated* ground of a decision but the
science was wrong or abused, the application is eligible and marked `asserted_heredity` = yes.

**E2. Substantial adoption, in actual use.** Measured with the measure of its own domain. No
common score is computed and measures are never compared across domains.

| domain | measure | `widespread` | `narrower` |
|---|---|---|---|
| crops, livestock, fermentation, enzymes | share of area, animals, volume or producers | at least 50 % in one named country, or 25 % of the world | documented recurrent commercial use below that |
| screening and testing programmes | share of the eligible population | at least 50 % in one named country | at least 5 years of routine service below that |
| treatment, vaccines, clinical diagnosis, transplantation | share of eligible patients, or patients per year | at least 50 % of eligible patients in one named country or national registry, or 1 million people in total | at least 5 years of routine service below that |
| identification, kinship, ancestry | people or cases | at least 1 million people profiled or tested in total, or 100,000 cases a year | at least 5 years of routine service, with counts |
| surveillance, conservation, research | share of the responsible institutions, countries or cases | a majority of them in a defined network or country | at least 5 years of operational use, with counts |

`narrower` also needs one documented mark of historical or social importance: a law, a court or
public inquiry, a national programme, or an effect on over 1,000 people. For coercive programmes
the count is of the people subjected to them.

Approval, invention, feasibility, a recommendation, a sales forecast or a market value in money
is never evidence of adoption. A figure published only by a seller or its trade body cannot by
itself make an application `widespread`; it is recorded and the tier drops to `borderline`.

**E3. Elapsed time.** `year_substantial` is the earliest year for which a source shows the
E2 threshold met (a conservative, late estimate: use may be earlier). Base lag: **10 years**. Hence
`eligible_from` = `year_substantial` + 10, and E3 is met if this is 2026 or earlier. Alternatives,
computed for every application: 5 and 20 years, and 0 years from first routine use. The 10 years
are a judgement, not a measured value: long enough for a use to be known outside the profession
and for a work to be written and produced.

## 4. Dates, geography, language

Real-world use of any date up to 2026-12-31, in any country. Adoption is stated for the named place
of the evidence and is never generalised to the world. Sources in English or Spanish; the bias
towards North America and Europe is reported.

## 5. Sources and search

Order of preference: (1) official statistics and registries; (2) peer-reviewed adoption series and
surveys; (3) systematic or narrative reviews and professional or inquiry reports; (4) trade
bodies. Encyclopaedias only lead to other sources and are never cited.

Search tools: Europe PMC (API), general web search, and the sites of statistical offices, registries
and professional bodies. For each sector of the table in section 3 there is at least one *open*
query that names no application ("genetic technologies adoption survey ..."), to find uses
beyond the brief's examples, and at least one query for each candidate. Every query is kept in
`work/search_log.csv`. A sector closes when a further query adds no new eligible application, or
after 8 queries for one candidate without adoption evidence, which then goes to `exclusions.csv`.

A source is cited only if it was opened. `access` says how much was read: `full_text`, `abstract`
or `web_page`. `locator` gives the page, table, section or paragraph. A number seen only in a
search-result summary is not evidence.

Each source has a `role`: `scale` (actual use), `genetic_contribution`, `date`, `benefit`, `harm`,
`context`. Evidence of benefit never counts towards E2.

## 6. Evidence grade

- `A`: the threshold figure, with its denominator where the measure is a share, comes from an
  official statistic, a registry or a peer-reviewed study, and it was read at the locator.
- `B`: the figure is secondary (quoted from another source), read in an abstract without its
  method, or has no denominator where one should exist.
- `C`: indirect or partial. Not enough for the primary list.

## 7. Outcome for each candidate

- `primary_widespread`: E1, E2 `widespread`, E3; grade A or B.
- `primary_narrower`: E1, E2 `narrower`, E3; grade A or B.
- `borderline`: E1 holds, and E2 or E3 is uncertain, partial or not yet met.
- `excluded`: E1 fails, or no actual use was found.

Expected benefit, harm, or supposed interest for fiction is never a reason for any of these.

## 8. Pilot selection

Done once, on the finished catalogue, by a script that reads only the catalogue.

Fields: `food_and_farming`, `industry_and_fermentation`, `treatment`, `testing_and_screening`,
`identity_and_kinship`, `surveillance_and_conservation`.

1. Candidates: `primary_widespread` only.
2. Within each field, rank by: (a) grade A before B; (b) direct genetic contribution (`selection`,
   `reading`, `engineering`) before `inherited_phenotype`; (c) earlier `year_substantial`; (d)
   application ID in alphabetical order.
3. The pilot takes the first of each field, so 4 to 6 applications. A field without a candidate
   stays empty and this is reported.
4. Mechanism balance: the pilot must contain `selection`, `reading` and `engineering`. If one is
   missing, the first application of that class (same ranking, across fields) replaces the pilot
   application of its own field.
5. Reserve: all remaining `primary_widespread`, ordered by their rank in their field, and within
   equal rank by the same keys; then `primary_narrower` by the same keys.
6. A **benchmark** may be added outside the pilot, with a written reason that does not rest on film
   data. It is marked `benchmark` and never counted as a pilot application.

After the freeze nothing is replaced. If a pilot application proves unusable, this is reported and
the next reserve is added openly, with the original kept.

## 9. Data conventions

No empty cells: `not_applicable`, `not_stated`, `not_found`, `ongoing`, `none`. Shares are given
with numerator and denominator where the source gives them.

## Amendments

**A1 (2026-12-31, version 1.1).** Blood groups and HLA. Version 1.0 put every blood-cell or tissue
antigen under `reading`. That blurs a distinction the brief asks for. The class now depends on the
inference: it is `reading` when the inference goes through genotype or inheritance (blood groups
used to exclude a father; HLA typing used to find a donor among relatives or in a registry of HLA
types), and `inherited_phenotype` when only the present compatibility of a phenotype is used (ABO
and RhD typing before a transfusion). Seen by then: evidence for crops, dairy cattle, insulin,
newborn and prenatal screening, paternity, DNA databases, sterilisation and donor registries.
Nothing had been read on the adoption of blood grouping, no catalogue existed and no pilot had
been selected.
