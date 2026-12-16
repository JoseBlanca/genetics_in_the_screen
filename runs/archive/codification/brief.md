# Brief: propose a codification of genetics stories in film and TV

## The project

"Genetics on Screen" is a database of about 700 fiction films and TV works in which genetics or
inheritance plays a part (cloning, genetic engineering, eugenics, hereditary disease, nature versus
nurture, DNA identification, engineered pathogens, mutants, hybrids, designed children...). The
curator is a geneticist. The goal of the analysis is to find out, from the data and not from
prior theory, what kinds of stories these works tell about genetics: who intervenes in heredity,
on whom, why, with what consent, with what results, and who pays or benefits. Story types,
scientist types and the moral shape of these stories should come out of clustering the coded works.

## The structure the curator has chosen

Each work is coded as a set of **participants** (characters, groups, beings, things, with stable
traits) and an ordered list of **actions**. Every action has the same shape:

> an **agent** does an **act** to a **patient**, **with or without consent**, for a **purpose**;
> the **aim is achieved or not**; and the action has **outcomes** for each patient.

This follows semantic roles (case grammar) and the agent-patient dyad of moral psychology. The
ordered actions are the story beats; work-level descriptions (who the victims are, whether a
created being is both victim and victimiser, how often consent is missing) are computed from them.
A few things that are not actions may remain work-level facets (setting, tone...). Some genetic
situations have no human agent (natural inheritance, a natural mutation); the model must handle them.

## Your task

Propose the vocabularies for every slot of this structure, and any participant traits and
work-level facets you think are needed, designed specifically for what this corpus is about:
genetics and inheritance. Think about what a geneticist and a film scholar would want to compare
across 700 works. Say what you would leave out and why.

## Design rules set by the curator (binding)

- Hierarchical vocabularies like biological ontologies: each level uses one criterion; siblings are
  mutually exclusive; give a decision key (the order of questions that picks one leaf).
- Each value says one thing only: never mix what a being is, what it is for, what it does, how it
  was made, who suffers, or how the story judges it. (Example: "monster" was rejected because it
  mixes the kind of being with its actions; "enhanced human" because enhancement is a purpose.)
- Every vocabulary has an explicit `none` (or equivalent), so an empty slot is distinguishable from
  an uncoded one.
- Several values may apply to the same work or action; that is fine.
- Keep vocabularies small (roughly 4 to 15 leaves); it must be codable by a local LLM and reviewable
  by one person.
- The purpose of an intervention (what it does in the world: cure, weapon...) is distinct from a
  person's motive (what they seek: money, love, curiosity).

## Ground your proposal in the corpus

Do not design from theory alone. Look at real works:
- `agents/tag_discovery/open_codes_*.json`: a local model's free descriptions of all 696 published
  titles (biological element, threats and creatures, setting, scientists, institutions, conflict and
  outcome, social themes, motifs). Count and read them.
- `agents/tag_discovery/keyness.md`: words over-represented in these plots compared with film plots
  in general.
- `data/dossiers/<imdb_id>.md`: a source-cited summary of each work; `data/titles/<imdb_id>.json`:
  the project's current data (themes, practitioners with role, motive, affiliation, framing).
- Code at least 12 varied works with your proposed vocabulary as a test (include a cloning story, a
  eugenics story, a hereditary-disease or nature-versus-nurture drama, a pathogen or zombie story, a
  hybrid or created-creature story, a forensics story, and a comedy or children's work). Report
  what did not fit and how you fixed it.

## Rules

- Work only in your own folder (given below). Do not edit anything else in the repository.
  Do not commit. Do not download anything; do not use `source_data/`.
- Run Python with `uv run`.

## Output

`proposal.md` in your folder:
1. Your vocabularies, each as a tree with one-line definitions and a decision key.
2. Participant traits and any work-level facets, likewise.
3. The test codings of your 12+ works, compact, and what you learned from them.
4. Key design choices and alternatives you rejected, with reasons.
5. Open questions for the curator.
Keep it as long as needed but no longer; trees and tables over prose.
