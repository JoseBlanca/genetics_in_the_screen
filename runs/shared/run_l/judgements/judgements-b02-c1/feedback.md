# Feedback, judgements-b02-c1

Works: tt0264429, tt0290095, tt0290884, tt0304564, tt0318627.
`codify.py check --stage judgements`: 0 files with problems.

## (a) The sheet: unclear, missing or forced choices

- **Fields with relevance `mention`** (§0, §9). The sheet says "every field that drives the story", but not
  that `mention` means it does not drive it. I gave direction, outcome and portrayal only to `central` and
  `relevant` fields, in all five works.
- **Two records when a person also works in genetics** (§10; tt0264429 Leung, tt0318627 Ashford and Isaacs).
  The sheet does not say in which record `genetic` goes. I put it with `medical_research`.
- **Is someone who identifies an engineered germ a practitioner of `genetic`?** (§9; tt0290095 Del Blaine).
  I read no, so the film's good scientist has no description, although the enrichment describes her well.
- **Geneticists with no coded act** (§9; tt0264429, the killed geneticists). Recorded with `fields: none`.
- **A villain killing the scientists who could undo his product** (D5, §9; tt0264429 action 9). It is a maker
  keeping his product (`1`) or an attack on good practice (`-1`). I took `1`, from the coded purpose.
- **Cover-ups and destroying evidence** (D5, D5b; tt0318627 actions 10, 23, 25). `1` when it lets the
  programme go on, `0` for a response to the consequences; action 23 is both. I gave `0` to 10 and 23, `1` to 25.
- **A well-meant making whose harm comes through someone else** (§5, §6 first row; tt0318627 action 2).
  The row would condemn the act; the film clears the maker. I gave `contested`.
- **A maker's control of an altered person when the facts code only medicine** (D5; tt0318627 actions 26, 29).
  I gave `1` toward `genetic`. It means a practitioner of `genetic` with no genetic act in the facts.
- **A former practitioner who does nothing of the field in this work** (§9; tt0304564 Mewtwo). Recorded as a
  practitioner because of his backstory act, with direction `0`.
- **`turn_after` after a moral tension** (§10; tt0290884 Jennifer Ryan). The sheet ties it to "violate and then
  repent"; she regrets a making coded as a tension. I gave the order of the regret.
- **Clashes that are not real disagreements** (§4, J2; tt0304564 action 16, Ash's group and Meowth). MT-D2
  endorses them and MT-A2, answered `compromise`, contests them. A celebrated compromise always does this.
- **`veterinary` with no practitioner** (§9; tt0304564). Those who give the water do not do it as their work.

## (b) Scientist descriptions

- Three to six sentences fit almost everybody. Six was tight for Moloch, Banning, Scott, Umbrella and Cain.
- Too thin: the scientists who made Mewtwo (three sentences), Umbrella's scientists, the Banning
  Corporation, the Shadow Group, Zeus, and Isaacs as a doctor (one scene, unlabelled lines).
- For organisations the enrichment has no section of its own; I wrote them from the dossier and the facts.
- Lines without a speaker limit some portraits: Cullen Calix's objection to the use of the spring, on which his
  `contested` rests, and Ashford's "Up the dosage."

## (c) What the facts or the conflicts lacked

- `story_end` is missing for participants killed by a coded act: Lundeen and the agent (tt0290095); Fred
  (tt0290884); Wells, the officers, the guard and the people of the city (tt0318627). I gave fates and doubts.
- tt0304564: Cullen's objection has no action, so his side of MT-B3 rests on the enrichment only.
- tt0264429: Leung's final cure of Kan is only implied and not coded; Moloch's programme has no end.
- tt0264429 action 18 joins two deaths by different hands (Snake by Black Mask, Wolf by Thorn).

## (d) Minutes per work

The five works took about 6 minutes of clock time in all (02:41 to 02:48), a little over 1 minute each. They
were read and written overlapping, so I have no separate time for each. The sheet and format were read just before.

## How the files were made

I judged each work from its files and wrote the values, directions and reasons in `scratch/work_<id>.py`.
`scratch/build.py` put them into the format, looked up what the entries carry (§4), and stopped if a minimum-set
element, a carried element or a reference was missing.
