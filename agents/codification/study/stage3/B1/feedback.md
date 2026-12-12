# Feedback, agent B1 (stage 3)

Works: *Island Claws* (tt0080933), *Warning Sign* (tt0090293), *Stargate SG-1* (tt0118480),
*NightMan* "Constant Craving" (tt0660911), *Star Trek: Voyager* "In the Flesh" (tt0708912).

## 1. Per work

- **Island Claws.** The film leaves the cause of the giant crabs open between a nuclear spill and
  "suggestions of genetic tinkering". The `contested` agent works for *who*, but the template then
  has no way to give a purpose, motive or foresight per candidate, so they are all `not_stated`.
  Prominence (`subplot` or `mention`) and whether radiation is "framed genetically" were coder
  calls. The derived value (negative) comes almost wholly from two directions that depend on the
  open cause.
- **Warning Sign.** S1(e) puts the whole siege on the thread: 24 actions, mostly fights between
  infected and uninfected people. The hard calls: whether a bacterium that makes people "homicidal
  maniacs" is `modify` (zombie-like) or `damage`; whether the antidotes are biological agents
  ("inoculate", "antibodies") or drugs ("contains Thorazine"); and the agency of infected people
  (instinctive or intentional).
- **Stargate SG-1.** The series dossier gives one or two sentences per story. The unit rule asks for
  units, so I named nine (five arcs, four episodes), but most have no stated resolution. I did not
  read the eleven episode dossiers the series dossier says it was built from (the rules say a work
  is coded from its own dossier). Context has one value per work, which does not fit nine stories.
- **NightMan "Constant Craving".** A vampire's cure is called "DNA strand manipulation". The
  purpose of becoming human again has no clean term (`heal`, `evade` or `mastery`). The
  transforming bite was not done for that purpose (she says "This is not possible. Unless when I
  bit you..."), so the act's purpose and its unforeseen genetic result split awkwardly.
- **Voyager "In the Flesh".** Mostly identification tests (direction 0 by rule). The portrayal
  rests on three small acts: an extraction ordered from a captive, the trade for the genetic
  techniques, and the engineered roses. Whether one line ("genetic impurities") is an idea about a
  group's heredity decides `heredity_stance` on its own.

## 2. Unclear or contradictory rules

1. **Counting actions decides the derived value (§4, tiers; `2_facts.md` S3, S8).** The tier rule
   adds actions, so how finely a coder splits a sequence changes the result. In *Warning Sign* the
   cure is four actions (test, create, trial, mass treatment) and the weapon one, which gives
   `mixed`; with the cure merged the result is `negative`. In the Asgard unit and in *Voyager* the
   result sits exactly on "a third" (2 to 4, 1 to 2), so one more or fewer action flips it.
2. **A contested cause and the direction rules (§4).** "Others ending a threat that comes from the
   being's making: −1" and "the frame of the world counts" both assume the making is known. When a
   film leaves the cause between radiation and genetics (*Island Claws*), the rules do not say
   whether the monster's death points −1 or 0. Here that choice is the whole portrayal.
3. **The plot-device rule against the MacGuffin rule (§4).** The *NightMan* dossier calls the
   genetics "a pseudo-scientific gloss". "A MacGuffin with a maker counts" and "a plot device
   points 0" give opposite answers, and the line between them ("acted on as a product of science")
   is thin for a vampire who calls her cure DNA manipulation.
4. **Units for a thin series dossier (`1_foundations.md`, Units).** The rule says to code "a series
   of very many episodes with a one-paragraph dossier" as one arc, and to code in units when there
   is more than one genetic story. The Stargate dossier is several paragraphs, but one sentence per
   story. The number of arcs the coder names changes the pooled vote. It is also unclear whether a
   series dossier that says it was built from episode dossiers lets the coder read them.
5. **Agency of infected humans (§2.2).** The key puts "zombies" under `instinctive`, but the
   infected in *Warning Sign* still plan ("Kapoor, who wants to kill them") and one sacrifices
   himself. The rules give no test for a person whose mind a pathogen has changed.
6. **The `modify`/`damage` line for pathogens (§2.3, key 2).** "Transforms its host (zombie)"
   against "only sickens or kills": a pathogen that changes behaviour and is cured by an antidote
   is on the line.
7. **Biological agent or drug (§2.4).** The framing test fails when the same remedy uses both
   kinds of words ("antibodies" and "Thorazine").
8. **A ban on breeding: `rule` or `prevent` (§2.3).** The tree lists "a ban on breeding" under
   `prevent`, but key 6 sends any decision by a state or law to `rule`. A ban whose effect is not
   shown (the System Lords forbidding the Harcesis) fits both.
9. **Who is agent when a series dossier only says "X has clones".** I coded `not_stated`, which
   removes the maker from the portrayal tiers.

## 3. Vocabularies

- **Missing:** `trait` has no value for inherited memory or knowledge (Goa'uld genetic memory,
  Anna as "a conduit to access the genetic memories": proposed `memory`). `purpose` has no value for
  changing one's own kind (a vampire becoming human: I used `heal`). There is no act for giving a
  thing (a gift of engineered roses: I used `accept`).
- **Hard to tell apart:** `rule` and `prevent` (a ban); `free` (release of a pathogen) and
  accidental spread inside a sealed building; `conceal` and a half-truth (Erica's cover story is
  partly true).
- **Never used in my works:** `transmit` with intentional agency, `substitute`, `raise`, `swap`,
  `upbringing`, `proxy_deceived`, `contested` for kind.
- **Context:** `audience` has nothing to go on in most dossiers (I used `not_stated`). Context
  needs a per-unit form for a series coded in units (proposed).

## 4. What the coding misses, and what seems useless

- **Misses:** whether a genetic cause is the film's claim or one hypothesis among others (*Island
  Claws*). A flag for "genetic cause contested with a non-genetic one" would keep such films apart
  in the analysis. The coding also misses the source of a rescue: in *Warning Sign* the cure comes
  from "natural biology" (pregnancy) after the lab's own antidote fails, which is a point about
  science the act list flattens into +1 acts.
- **Seems useless here:** the many non-genetic fights that S1(e) brings in (*Warning Sign*: about
  ten of 24 actions are fights among the infected, all direction 0). They cost most of the coding
  time and carry no portrayal.

## 5. central_conflict first

It was easy for the films and episodes. For Stargate I wrote one sentence for the series and one
per unit, and I added the Harcesis unit's sentence after the others but before any coding. The
coding did not make me want to change the sentences. It did show that *Warning Sign*'s sentence
(the government would rather let them die than lose its secret) names what the derived value
weighs least: the cure actions outnumber the cover-up.

## 6. Changes I would make, ranked

1. **Make the tier sums less sensitive to segmentation.** Weigh by distinct agents or acts of the
   practice, or merge consecutive actions with the same direction and the same agent group, before
   applying the "a third" threshold. The *Warning Sign*, Asgard and *Voyager* results depend on
   the splitting.
2. **Give a rule for contested genetic causes.** Directions that depend on the making (a monster
   killed, the world's frame) should be 0, or halved, when the work leaves the cause open between a
   genetic and a non-genetic one.
3. **Make the thin-series rule decisive.** Fix a minimum of evidence per unit (for example a stated
   resolution, or at least 3 actions), below which stories are pooled into one thin arc. Say
   whether a series dossier's cited episode dossiers may be read.
4. **Code context per unit** for series coded in units.
5. **Settle the agency of infected people** and the `modify`/`damage` line for pathogens that
   change behaviour.
6. **Add trait `memory`**, and a purpose for changing one's own kind, or say which existing term
   to use.

## 7. Time and effort

Most of the effort went into *Warning Sign*'s 24 actions (S1(e) puts the whole siege on the
thread) and into choosing the units for Stargate. Deciding directions took little time where the
worked readings fit. Most time there went into the edge cases above, and into checking whether a
derived value that sat exactly on the threshold came from the work or from how I had split the
actions.
