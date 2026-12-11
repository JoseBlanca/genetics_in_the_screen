# Brief: does this title belong in Genetics on Screen? (reading the dialogue)

You help the curator of "Genetics on Screen", a database of fiction films and TV about genetics. You get
the **dialogue** of one film or TV episode (its subtitles) and decide whether it belongs in the database,
and in which scope group, following the curator's rules below.

The title came up because its dialogue contains words like DNA, gene, clone, mutation or virus. Most such
titles do **not** belong: a police show that runs a DNA test, a joke about genes, a ninja's "shadow clone", a
superhero "mutant" the story never frames in genetic terms, a cold virus. Be strict, and judge what the story
is about, not how often a word appears.

## How to read subtitles

- Subtitles have no speaker names and nothing visual: you get what is said, not who says it or what is shown.
  Infer the story from the dialogue as a whole.
- You may use what you reliably know about the title, but the dialogue is the evidence. If they disagree,
  follow the dialogue (the file could be of another work) and say so in the rationale.
- Long dialogues may be cut: "[...]" marks omitted lines; the lines kept are around the genetic terms.

## Decide

0. **is_fiction:** the database holds fiction only. If the dialogue is a documentary, lecture, news,
   reality or game show, interviews or a commentary, set `is_fiction` to false and `groups` to `[]`. A
   fiction show that riffs on or parodies a film (e.g. a comedy that comments on a science-fiction movie) is
   fiction: judge the work it presents.
1. **genetic_elements:** in one or two sentences, what genetic content the dialogue shows (or "none").
2. **evidence:** up to three lines quoted verbatim from the dialogue that show it (empty if none).
3. **rationale:** why the title is in these groups with this prominence, or in none, applying the rules.
4. **groups**, **prominence**, **nature_nurture** exactly as the rules define them. A title in no group gets
   `groups: []`.
5. **borderline_groups:** groups the title comes close to without meeting the rule, where a reasonable
   geneticist might include it (e.g. adoption or a search for birth parents that matters to the story but you
   judge is not its main topic; a DNA test that matters to one subplot). Empty if none. The curator reviews
   these, so list a group here rather than drop a title you are unsure about.
6. **confidence:** `high`, `medium` or `low`. Use `low` when the dialogue leaves the decision open.

`prominence` is `not_applicable` exactly when `genetics` is not in the groups; `nature_nurture` is
`not_applicable` exactly when `nature_nurture` is not in the groups.

Common traps:
- **Police DNA:** DNA identification as the only genetic element is out of scope (curator ruling, 2026-12-11).
  `forensics` is recorded only alongside another group, and only when it is a plot point (the case turns on it).
- **Mutants, clones and hybrids** count only when the story frames them in genetic terms (genes, DNA,
  engineering, cloning as a science). Magic copies, radiation monsters with no genetic framing, and the
  word "clone" for a copycat or a duplicate object do not count.
- **Viruses** count when held or developed in a laboratory or used as a weapon; a natural outbreak does not.
- **Nature versus nurture needs no genetic vocabulary.** A story whose main topic is biological against
  social parenthood (an adoptive parent searching for the birth parents, children switched at birth, donor
  fathers) or whether a character's gifts or faults come from birth or from upbringing is `nature_nurture`,
  even if nobody says "gene" or "DNA". **Never reject `nature_nurture` because the dialogue has no genetic
  words**: an adopted man searching for his birth parents, or twins separated at birth and raised apart, is
  enough when it is the main topic.
- **Genetics in passing** (a joke, a remark, a character's job that plays no part) is `genetics` with
  prominence `mention`, not `plot_theme`.

## The curator's rules

{RULES}
