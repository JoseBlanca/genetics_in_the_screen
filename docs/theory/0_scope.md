# Coding genetics stories, 0: scope

Draft 1 (2026-12-15). Pass 0 of the coding (`pipeline_spec.md`): which titles enter the corpus,
in which groups, and how prominent genetics is in them. Taken from the scope part of the site's
evaluation rubric (`docs/agent_docs/evaluate_titles.md`, v6), whose rulings it keeps; the scope tagging
(`runs/archive/scope_tagging/brief.md`) applies it. The rest of the rubric (practitioners, outcome,
portrayal, themes, nature against nurture's answer) is now produced by passes 1 to 5
(`pipeline_spec.md` §4).

## 1. What counts as genetic

**The writer's framing decides, not scientific realism.** Something counts as genetic if the story presents it in genetic terms: engineering, cloning, breeding or selection programmes, genetic tests, sequencing, gene therapy, DNA identification, studies of heredity (including twin and adoption studies), or any change the story describes as affecting genes, DNA, mutation or heredity.

- **Pathogens:** for the general public, a virus held or developed in a laboratory, or a pathogen used as a bioweapon, is close to genetic engineering, so it counts even when the story never says it was modified. The scientists or military who hold, develop or deploy it are practitioners. Only a natural outbreak with no lab or weapons involvement does not count.
- **DNA as a tool:** DNA identification or DNA-keyed technology counts (e.g. a device programmed for one person's DNA). A plot whose only genetic element is that identical twins share the same DNA does not count.
- **Substances, serums and biotechnology:** these count if the story presents them as changing genes or DNA, as creating hybrids, or if their effects are inherited (e.g. a drug whose powers pass to children). This applies to alien or fictional biotechnology too.
- **Hormones, drugs, chemicals, radiation, surgery and magic** do not count when the story does not frame them in genetic terms.
- **Reproductive technology** (sperm donation, IVF, artificial wombs) does not count by itself; such a title qualifies only through another rule, e.g. nature versus nurture as a main topic.

## 2. Groups and prominence

Every title gets a `scope` with one or more **groups**:

| Group | What qualifies | Discovery |
|---|---|---|
| `genetics` | Genetic science or technology (engineering, cloning, hybrids, mutation, gene therapy, genetic tests, sequencing), lab-held or weaponised pathogens, a hereditary disease the story presents as inherited and makes central, or a character presented as a geneticist. | Searched actively |
| `eugenics` | Improving a population by controlling who reproduces: breeding programmes, forced sterilisation, hereditarian social policy (*Where Are My Children?*, *Blood of the Condor*, the *Dune* breeding programme). Must be a plot element, not a passing remark. | Searched actively |
| `nature_nurture` | Heredity versus upbringing is a **main topic** of the story (*Mighty Aphrodite*, *Delivery Man*). A remark that a child resembles a parent does not qualify, not even as a mention. | Searched actively |
| `forensics` | DNA identification (crime, paternity, relatives, remains) is a **plot point**. A passing DNA test does not qualify. Recorded only alongside another group: a title whose only genetic element is forensics is out of scope. | Added only when found; not searched for |

A title can belong to several groups: *GATTACA* is `genetics` and `eugenics`; *The Boys from Brazil* is `genetics` and `nature_nurture`. The site's default view is genetics (plot theme) and eugenics.

Rulings that decide the group:
- **DNA identification as the only genetic element** puts a title out of scope (empty group list), not in `genetics`. `forensics` is still recorded on a title that is in another group, when DNA identification is a plot point. When a title also has other genetics, DNA identification is part of its genetics too.
- **Eugenics without genetic technology** (breeding, sterilisation, hereditarian policy) is `eugenics` only. Eugenic aims pursued with genetic technology are both groups.
- **A hereditary disease** is `genetics` (plot theme) when it is central and the story presents it as inherited; if the story never presents it as inherited, it does not count.
- **Clone stories** are also `nature_nurture` only when the story makes upbringing versus genes an explicit question.
- **Reproductive technology** alone (sperm donation, IVF) belongs to no group; it can qualify through another group (e.g. `nature_nurture`).
- **Inherited character** (evil, madness, a compulsion to kill) as a main topic is `nature_nurture`, not `genetics` (*The Bad Seed*, *La Bête humaine*). The hereditary-disease ruling covers diseases, not character.
- **Biological versus social parenthood** as a main topic (donor fathers, adoption, children switched at birth) is `nature_nurture`.
- **Innate versus environment without heredity** (feral children, "born or made") is `nature_nurture` only when the story or its makers frame it explicitly as nature against nurture. A debate left implicit does not qualify (*East of Eden*).
- **Mutations caused by radiation, a nuclear experiment or accident, or chemical pollution** are not genetics, even when inherited, unless the story frames them explicitly in genetic terms (genes, DNA, hybridisation, GMOs). Without that framing it is atomic or nuclear fiction, outside this site (*The Invisible Boy*, *Fallout*, *The Fantastic Four: First Steps* are out). With it, it counts: in *E-I-E-I-(Annoyed Grunt)* plutonium triggers a tomato–tobacco hybrid presented as a GMO.

**Prominence** (genetics group only): `plot_theme` if removing the genetic element would change the story. This includes genetics that only appears in the backstory but creates the premise: when the story's central threat or character exists because of genetic work (Khan in *The Wrath of Khan*, the virus in *28 Days Later*, the dinosaurs of the *Jurassic Park* sequels), it is `plot_theme` even if the film does not dwell on it. `mention` only when the genetic element is incidental to what happens: a passing reference to DNA or genetics, a geneticist whose profession plays no part, mutants or clones the story barely frames in genetic terms. Outside the genetics group, prominence is `not_applicable`.

The answer to nature against nurture (what the story favours) is no longer coded here: it is
derived from the account AC-H1 (`3_judgements.md` §15.4).

## 3. Which titles are coded in full

Passes 1 to 3 (facts, conflicts, judgements) code in full the titles in scope whose genetics is a
`plot_theme`, and the titles in the groups `eugenics` and `nature_nurture`. Every other title in
scope (genetics only mentioned, forensics alongside a mention) gets its scope and its tags (pass 4)
only.
