# Plots as sequences of events (draft 3, 2026-12-23)

Analysis only: nothing here goes into the coder sheets, the prompts or the codings. Each story is
written as a short sequence of events, so that stories can be aligned and their shared parts found.
Status: draft for the curator; tried by hand on nine stories (`examples.md`).

## 1. What is written for each story

1. **Retelling**: 4 to 6 sentences on the central conflict and how it ends. Roles instead of names; no
   place, period, species, franchise or genre.
2. **Cast**: which character or group has each role.
3. **Events**: 5 to 15, each `ROLE verb ROLE`, in the order they happen in the story's world, not the
   order they are shown. Backstory comes first.
4. **Whose story**: the role the story follows most closely.

An event is a turn of the main plot: without it, the retelling would no longer make sense. Subplots,
repeated fights and scenes that only illustrate are left out. The same event happening several times in a
row is written once. Plans never attempted are not events.

## 2. Terms: three levels

The terms and their meanings are in `levels.csv`. A coder uses only the **fine** terms (24 roles, 41 verbs).
Each belongs to one medium term (12 roles, 30 verbs) and one coarse term (6 roles, 10 verbs), so a script
derives the other two codings and nothing is coded again. MADE and BORN stay apart at every level.

## 3. Rules

- A role says what someone does in this plot, never whether they are good or bad.
- A character's role comes from their part in the **central conflict**, not from their job or from everything
  they are. There is no order among the roles.
- **A role may change once**, at a turning point that changes that part (someone born different is altered by
  people; an enemy becomes the lover; a maker changes himself). The character then has two entries in the
  cast, the second with the event it starts from. Without such a turn, one role for the whole story.
- **MADE** is anyone made or altered by people, whichever side they are on: two made beings on opposite sides
  are both MADE. **But whoever does the making in the central conflict is a MAKER, even if they were made or altered
  themselves** (the curator, 2026-12-23): altered people who abduct someone and alter them are the maker, and the one
  they alter is MADE. A made being who makes or alters someone in a single act, or alters itself, stays MADE. Whoever inherits a change that people made in a
  parent is MADE (CHANGED), not BORN (the curator, 2026-12-20).
- **A germ**: those it only sickens or kills are PEOPLE, also when it is passed on at birth. Those it turns into
  something else are MADE (CHANGED).
- **ORIGINAL** includes those who are merged into a being.
- **HERO or POWER**: an officer, agent or captain who investigates, fights or rescues as a main character is HERO.
  POWER is the institution, or those who speak for it, when it decides over others.
- **MAKER**: a scientist who only seeks a cure for what others made is HERO.
- A company or state that makes the being is the maker, not an authority (the curator, 2026-12-23).
- A maker who is also the being's mother or lover stays a maker.
- When a scientist makes something for a company, a state or a family, both are makers, each with its fine
  role; each event takes the one who acts, or who decides it when they act together.
- `reveals` is telling; `learns_origin` and `learns_secret` are finding out. One turn is written once, from the side
  that matters to the plot.
- Learning someone's origin, blood or genes is `learns_origin`; any other secret is `learns_secret` (the
  curator, 2026-12-23). When both are learnt, both are written.
- `COPY learns_origin COPY`: the being learns what it is. `BORN_SUSPECT hides_origin BORN_SUSPECT`: someone
  conceals their own blood.
- `dies`, `transforms`, `decays` and `escapes` may have no patient: write `-`.

## 4. Three marks on an event


- **(tried)**: it is attempted and fails. An outcome the work leaves open is not `tried`; say so in `notes`.
- **(why: ...)**, only on `makes`, `copies`, `alters` and `breeds`: `love` (to save or bring back someone),
  `cure`, `knowledge`, `power` (weapons, rule), `profit`, `better_people`, `accident`, `other`, `not_stated`. An accident on
  the way to a purpose takes the purpose; `accident` is for a making nobody wanted.
- **\***: a key event. 3 to 5 in each story: the shortest outline that still tells it. They give a short
  version of every sequence, to compare with the long one.
