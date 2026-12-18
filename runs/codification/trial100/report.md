# The 100-work codification trial: report (2026-12-18)

## What ran

100 works drawn from the database (films, series, episodes, 1912–2025). Each went through the
whole coding:
- the dossier enrichment;
- the facts (who does what genetic act, to whom, why);
- the moral conflicts, by two analysts and an adjudicator;
- the judgements (how the work presents each act and person), by two analysts and an adjudicator;
- the tags;
- the scripted derivation of the site's values.

Phase 1 (20 works) compared the two sheets; sheet B was chosen. Phase 2 (80 works) used sheet B.
The 20 phase-1 works were later re-judged by the team approach. Three revision batches then
applied the curator's decisions 22–31. Final codings: `derived_final/`; final tags:
`derived_final/tags_settled/`.

## Reliability

- **Portrayal:** the two phase-2 analysts, judging blind, gave the same overall portrayal in 94% of
  works (Krippendorff's α 0.89). The phase-1 redo, by a new team, matched one of the first coding's
  analysts in 26 of 27 rows.
- **Conflicts:** two independent teams coding the same ten works agreed at α 0.86 after
  adjudication. How central each conflict is stays the weakest field (about 0.6).
- **Tags:** the rule-made tags were unreliable (α 0.18–0.45 on eight tags). Since decision 30 a
  tagger decides each tag, and the rule only flags cases for a second look. The adjudicators
  overruled the rule in about 70% of the 226 flagged cases.

## Validity: the ten-work check

The curator read plain summaries of ten works.
- **Portrayal right in 7.** *Zardoz*, *Man of Steel*, *Space Seed*, *Heroes*, *Mouse*, *Twisted
  Nerve* and *Terminus*; *Terminus* rests on thin sources.
- **Portrayal wrong in 3:**
  - *Dune*: read as mixed; the curator reads it negative.
  - *The Omega Man* and *Save Sandra*: both rested on ordinary medicine counted as genetics.
    Decision 31 fixed this rule in 27 works, and the portrayal changed in five of them (these two,
    *Dune*, *Chuck*, *Arrow*).
- **Tags:** most corrections removed tags given too freely.

## Results

Overall portrayal of the 100 works: 66 negative, 17 mixed, 3 neutral, 4 positive; 8 works in scope
only as nature versus nurture are not rated (decision 32); 2 are out of scope (*We Need to Talk
About Kevin*, *Hamara Khandaan*).

Curator's review of the positive works (2026-12-18): *Brilliant*, *Doraemon: Nobita and the Birth
of Japan*, *Babylon 5* "Darkness Ascending" and *The Escape* (low confidence: favour towards
eugenics, thin sources) stay positive; the positive storylines "ATA gene" (*Stargate Atlantis*) and
"Julian" (*Riverdale*, very minor) too; "The Beast of Bolnar" (*Painkiller Jane*) becomes neutral.
Lesson: coders tended to read a DNA test that settles a mystery as a positive portrayal; a test is
judged by what the work does with it (in *Painkiller Jane* the same test sorts people for
internment).

## Rule changes during the trial

Decisions 22–32 (`compare/clarification_decisions.md`). The ones that changed values:
- who counts as doing genetics (24);
- a work's main genetic act always stays judged (27);
- a return to the natural way is not a cure (28);
- IVF alone is not genetics (29);
- tags are set by judgement (30);
- ordinary medicine is not genetics (31).

## Recommendation for the full database

Use the trial's pipeline as it stands:
- facts by one Opus coder;
- conflicts and judgements by two Opus analysts and an adjudicator;
- tags by a tagger, with the rule as a check;
- then the derivation.

Keep a curator spot-check of plain summaries, about one work in ten. It found what the agreement
figures could not: a shared misreading of a rule.

## Open items (`compare/pending_problems.md`)

- **Closed in the cleanup (2026-12-18, `batch4/`):** the check gaps (the checker now carries
  `contested` to any element on both poles of a two-goods conflict, as the sheet says; the rest
  judged by a reviser), so only *Kevin*'s no-genetic-thread reading is flagged; *Kevin* taken out of
  scope in the database; the four leftover ordinary-cure acts in *Heroes* and *The Omega Man*; the
  directions in *Virus* and *The Lottery*. No portrayal changed.
- ***Terminus*:** dossier needs more sources.
- **Main-act choices to confirm:** *Painkiller Jane*, *Mutant Mayhem*, *Criminal Minds*,
  *Heredity*.
- **Before the site:** the site's tag schema, and the `eugenic_enhancement` tag in the site.
