# Plots as sequences of events (draft 2, 2026-12-23)

Analysis only: nothing here goes into the coder sheets, the prompts or the codings. Each story is
written as a short sequence of events, so that stories can be aligned and their shared parts found.
Status: draft for the curator; tried by hand on nine stories (`examples.md`).

## 1. What is written for each story

1. **Retelling**: 4 to 6 sentences on the central conflict and how it ends. Roles instead of names; no
   place, period, species, franchise or genre.
2. **Cast**: which character or group has each role.
3. **Events**: 5 to 12, each `ROLE verb ROLE`, in the order they happen in the story's world, not the
   order they are shown. Backstory comes first.
4. **Whose story**: the role the story follows most closely.

An event is a turn of the main plot: without it, the retelling would no longer make sense. Subplots,
repeated fights and scenes that only illustrate are left out. The same event happening several times in a
row is written once. Plans never attempted are not events.

## 2. Terms: three levels

The terms and their meanings are in `levels.csv`. A coder uses only the **fine** terms (24 roles, 38 verbs).
Each belongs to one medium term (12 roles, 27 verbs) and one coarse term (6 roles, 10 verbs), so a script
derives the other two codings and nothing is coded again. MADE and BORN stay apart at every level.

## 3. Rules

- A role says what someone does in this plot, never whether they are good or bad.
- Each character has one role for the whole story: the first **medium** role that fits, in the order MAKER,
  MADE, BORN, ORIGINAL, GERM, WORK, POWER, RIVAL, KIN, HERO, PEOPLE, CHANCE; then the fine term inside it.
  Exception: a maker who changes himself is a maker for that act and CHANGED afterwards.
- A company or state that makes the being is the maker, not an authority (the curator, 2026-12-23).
- A maker who is also the being's mother or lover stays a maker.
- Two makers, or two beings, share the role. If they take opposite sides, the lesser one is given the
  role of what they do (RIVAL, HERO).
- Learning someone's origin, blood or genes is `learns_origin`; any other secret is `learns_secret` (the
  curator, 2026-12-23). When both are learnt, both are written.
- `COPY learns_origin COPY`: the being learns what it is. `BORN_SUSPECT hides_origin BORN_SUSPECT`: someone
  conceals their own blood.
- `dies`, `transforms`, `decays` and `escapes` may have no patient: write `-`.

## 4. Three marks on an event


- **(tried)**: it is attempted and fails.
- **(why: ...)**, only on `makes`, `copies`, `alters` and `breeds`: `love` (to save or bring back someone),
  `cure`, `knowledge`, `power` (weapons, rule), `profit`, `better_people`, `accident`, `other`, `not_stated`.
- **\***: a key event. 3 to 5 in each story: the shortest outline that still tells it. They give a short
  version of every sequence, to compare with the long one.
