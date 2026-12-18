# The 100-work trial: launch log

Plan: `tmp/context.md` ("The 100-work trial"), `docs/theory/trial_plan.md`. Works: `works.md`
(drawn by `draw_works.py`, seed 20261216; approved by the curator 2026-12-16). Driver:
`code/run_passes.py` (plan, status, render, check, approve, choose); plan `plan.json`, state
`state.json`. Prompt templates: `prompts/<stage>.md`.

- Phase 1: the 20 double-coded works, sheets A and B side by side (two coders per sheet), facts
  coded twice. Then the curator chooses the sheet (`choose`).
- Phase 2: the other 80 with the chosen sheet, one coder per pass (conflicts: two analysts and an
  adjudicator); the 6 held-out works coded twice in every pass, in batches of their own.
- Stages, each with a gate: enrich → facts → conflicts → judgements; enrich → tags; derivations.

Curator's go-ahead for phase-1 enrichment: 2026-12-16 (rulings, Dossier enrichment 7–8).

Phase-1 enrichment approved 2026-12-16 ("commit and go on"); phase-2 enrichment launched the same day.

Templates ready: `facts`, `enrich` (the brief: `docs/agent_docs/enrich_dossiers.md`; series one
agent each, Opus; other works in fives, Sonnet). Still to write: `conflicts`,
`conflicts_adjudicator`, `judgements` (after the scientist description is added to the judgements
sheets), `tags`.

| Agent | Model | Launched | Result |
|---|---|---|---|
| enri-p1-b01-c1 | sonnet | 2026-12-16 | done: 5 files, 1 page fetched, all dialogue matches; Virus: MM-88 made by genetic manipulation (dossier said accidental); thin sources for She Demons, Miss Beautiful, Dobie Gillis; no questions |
| enri-p1-b02-c1 | sonnet | 2026-12-16 | done: 5 files, 5 pages fetched, all dialogue matches; Accidental Spy: Anthrax II made by an unnamed American biochemist, Park the middleman; question: does The Accidental Spy belong (engineered anthrax only)? |
| enri-p1-b03-c1 | sonnet | 2026-12-16 | done: 5 files, 6 pages fetched, all dialogue matches; Kevin: no genetic content found (only a critic's "bad seed"); dossier errors in Another World, Deep Blue Sea 2, Mommy's Little Princess, "8"; no questions |
| enri-p1-b04-c1 | sonnet | 2026-12-16 | done: The Red Virgin; dossier wrongly said no eugenic element (dialogue and reviews show it); no questions |
| enri-p1-b05-c1 | opus | 2026-12-16 | done: series file + 8 episode dossiers, 17 pages fetched, all 13 episodes' dialogue matches; dossier mixes in the 2023 revival; questions: 5 episodes without dossiers |
| enri-p1-b06-c1 | opus | 2026-12-16 | done: series file + 9 episode dossiers, 4 pages fetched, all 22 episodes' dialogue matches (series-level OPUS file is S1E14); questions: 5 borderline episodes without dossiers |
| enri-p1-b07-c1 | opus | 2026-12-16 | done (~35 min): series file + 10 episode dossiers, 4 pages fetched, all episode dialogue matches (series-level OPUS file is ep. 4); its question (full dossiers for arc-only episodes) is already answered by ruling 7: yes |
| enri-p1-b08-c1 | opus | 2026-12-16 | done: series file + 20 episode dossiers (agent split into 4 forks), 3 pages fetched; ep. 1 file is the Theatrical Cut (dialogue wanted), series-level file a recap special; questions: Theatrical Cut, Special |
| followup-p1/clone_high | opus | 2026-12-16 | done: 5 more episode dossiers (all 13 now), series file updated, no clip shows |
| followup-p1/painkiller | opus | 2026-12-16 | done: 12 more episode dossiers (21 of 22; S1E16 clip show excluded), series file updated |
| enri-p2-b01-c1 | sonnet | 2026-12-16 | done: 5 files (two held-out), 2 pages fetched; only Wounded has dialogue (matches); Tomorrow's Children sources disagree on sterilisation timing; no questions |
| enri-p2-b02-c1 | sonnet | 2026-12-16 | done: 5 files (Picnic held-out), 12 pages fetched, all dialogue matches; no questions |
| enri-p2-b03-c1 | sonnet | 2026-12-16 | done: 5 files, 4 pages fetched; Space Seed OPUS file does NOT match (another Star Trek episode; dialogue wanted); Zachary Wheeler no dialogue; no questions |
| enri-p2-b04-c1 | sonnet | 2026-12-16 | done: 5 files (Rabid held-out), 4 pages fetched, all dialogue matches; Anna to the Infinite Power: dossier follows Wikipedia against the dialogue; no questions |
| enri-p2-b05-c1 | sonnet | 2026-12-16 | done: 5 files, 2 pages fetched, all dialogue matches; cached wikipedia_en of Hamara Khandaan is a list of 1988 films; no questions |
| enri-p2-b06-c1 | sonnet | 2026-12-16 | done: 5 files, 3 pages fetched, all dialogue matches; DNA year 1996 (Wikipedia) vs 1997 (database); no questions |
| enri-p2-b07-c1 | sonnet | 2026-12-16 | done: 5 files, 5 pages fetched, all dialogue matches; cached wikipedia_en of the B5 episode is the series article (episode sources may share this fault); no questions |
| enri-p2-b08-c1 | sonnet | 2026-12-16 | done: 5 files, 3 pages fetched, all dialogue matches; No Ordinary Baby: dossier says ending unknown, dialogue shows it; no questions |
| enri-p2-b09-c1 | sonnet | 2026-12-16 | done: 5 files, 8 pages fetched, all dialogue matches; no questions |
| enri-p2-b10-c1 | sonnet | 2026-12-16 | done: 5 files, 3 pages fetched, all dialogue matches; Fringe dossier calls Peter Olivia's father; no questions |
| enri-p2-b11-c1 | sonnet | 2026-12-16 | done: 5 files, 5 pages fetched, all dialogue matches; Spermicide had no source folder (dialogue only); no questions |
| enri-p2-b12-c1 | sonnet | 2026-12-16 | done: 5 files, 9 pages fetched, all dialogue matches; no questions |
| enri-p2-b13-c1 | sonnet | 2026-12-16 | done: 5 files, 5 pages fetched, all dialogue matches; Seobok dossier invents a victim and the CIA's end; no questions |
| enri-p2-b14-c1 | sonnet | 2026-12-16 | done: 3 files, no pages fetched, all dialogue matches; no questions |
| enri-p2-b15-c1 | opus | 2026-12-16 | done: Gargoyles, series file + 9 episode dossiers (Mutates, Thailog clones, Hunter's Moon virus), 29 pages fetched; many OPUS files under the wrong episode; questions: engineered virus, Sanctuary, Kingdom, Vendettas, Monsters |
| enri-p2-b16-c1 | opus | 2026-12-16 | done: Dark Angel, series file + 25 episode dossiers (cap; 17 of 42 "no dossier yet"), ~52 pages fetched; 8 mislabelled OPUS episode files; dossier mixes in novels and the unproduced season 3 |
| enri-p2-b17-c1 | opus | 2026-12-16 | done: Yasha, series file + 11 episode dossiers (genetic premise), 4 pages fetched; series-level OPUS file is ep. 11 (re-file under tt2165501); dossier wrongly says nature vs nurture not discussed; no questions |
| enri-p2-b18-c1 | opus | 2026-12-16 | done: Stargate Atlantis (held-out), series file + 25 episode dossiers (premise judged not genetic), 54 pages fetched; 5 OPUS files hold another episode; questions: Travelers, four thin episodes |
| enri-p2-b19-c1 | opus | 2026-12-16 | done: Heroes, series file + 25 episode dossiers (cap; 53 of 78 "no dossier yet"), 48 pages fetched; 5 OPUS episode files do not match; questions: S1E19 vs S1E20, Fugitives/Redemption, unaired pilot |
| enri-p2-b20-c1 | opus | 2026-12-16 | done: V, series file + 15 episode dossiers (arcs Hybrid, Breeding programme), 21 pages fetched; OPUS mislabels: Red Rain, Hearts and Minds; questions: Siege, It's Only the Beginning, Pilot |
| enri-p2-b21-c1 | opus | 2026-12-16 | done: Guilty Crown, series file + 23 episode dossiers (22 eps + OVA; recap excluded), 16 pages fetched; no episode in OPUS (dialogue wanted for all); genetic-premise call put to the curator |
| enri-p2-b22-c1 | opus | 2026-12-16 | done: Riverdale, series file + 7 episode dossiers ("serial killer gene" arc), 12 pages fetched, all 137 episodes searched; questions: S2E21 prologue, three threads without dossiers (Blossom eugenics lines, Chic DNA test, Cheryl chimerism) |
| enri-p2-b23-c1 | opus | 2026-12-16 | done: Black Lightning, series file + 25 episode dossiers (cap; 33 of 58 "no dossier yet"), 29 pages fetched; S3E6 OPUS file holds S3E8; questions: genetic premise?, vaccine episodes without "gene" |
| enri-p2-b24-c1 | opus | 2026-12-16 | done: Nemesis, series file + 10 episode dossiers (genetic premise), 6 pages fetched, all dialogue matches; its question (setting-only episodes keep dossiers?) answered by ruling 11: yes |
| enri-p2-b25-c1 | opus | 2026-12-16 | done: All of Us Are Dead, series file + 12 episode dossiers (engineered virus taken as genetic premise), 4 pages fetched, all dialogue matches; questions: engineered virus as genetic premise?, S2E1 unreleased |
| enri-p2-b26-c1 | opus | 2026-12-16 | done: Triptych, series file + 8 episode dossiers (genetic premise: all episodes), 9 pages fetched, all dialogue matches; no questions |
| followup-p2/heroes | opus | 2026-12-16 | done: 52 more episode dossiers (all 77 aired now), ~73 pages fetched, quote check scripted; 9 mislabelled files, 8 episodes with no file; some dossiers quote 30-48 strings |
| followup-p2/black_lightning | opus | 2026-12-16 | done: 33 more episode dossiers (all 58 now), 33 pages fetched, series file rebuilt; quote check scripted; S3E6 file holds S3E8 |
| followup-p2/dark_angel | opus | 2026-12-16 | done: 17 more episode dossiers (all 42 now), series file updated; 4 more mislabelled OPUS files; C.R.E.A.M. dialogue wanted |
| followup-p2/riverdale | opus | 2026-12-16 | done: 6 more episode dossiers (S2E15-16 Chic test, S4E4/S4E8 chimerism, S5E17 DNA kinship, S6E16 paternity), series file rebuilt; questions incl. a forensic-DNA rule |
| followup-p2/atlantis | opus | 2026-12-16 | done: 6 more episode dossiers (Travelers, The Lost Tribe, Enemy at the Gate, Sanctuary, Irresistible, Harmony), Hot Zone and Coup D'etat kept, series file updated; borderline ones kept under ruling 15 |

Plan change 2026-12-16 (before any facts agent): every series gets an agent of its own in every stage, as in enrichment (a series now carries up to 77 episode dossiers). Enrichment batches unchanged.

| fact-p1-b01-c1 | opus | 2026-12-16 | done: 5 works, 69 actions, validator 0 errors, 1 warning kept; proposal: social_axis intelligence |
| fact-p1-b01-c2 | sonnet | 2026-12-16 | done: 5 works (Miss Beautiful minor), 50 actions, validator ok |
| fact-p1-b02-c1 | opus | 2026-12-16 | done: 5 works, 64 actions, validator 0 errors, 1 warning kept |
| fact-p1-b02-c2 | sonnet | 2026-12-16 | done: 5 works (Accidental Spy minor), 44 actions, validator ok |
| fact-p1-b03-c1 | opus | 2026-12-16 | done: 5 works (Kevin 0 actions, minor; proposes coding_basis no_genetics), validator ok. LEAK: saw the Kevin ruling in the recent-commit list of its starting context (commit 9c90b40d); read no forbidden file |
| fact-p1-b03-c2 | sonnet | 2026-12-16 | done: 5 works (Kevin 0 actions, thin), validator 0 errors, 1 warning |
| fact-p1-b04-c1 | opus | 2026-12-16 | done: The Red Virgin, 10 actions, validator ok |
| fact-p1-b04-c2 | sonnet | 2026-12-16 | done: The Red Virgin, 7 actions, validator ok |
| fact-p1-b05-c1 | opus | 2026-12-16 | done: Clone High, 3 units (same split as c2), 30 actions, validator ok |
| fact-p1-b05-c2 | sonnet | 2026-12-16 | done: Clone High, 3 units, 24 actions, validator ok; 5 premise-only episodes left uncoded |
| fact-p1-b06-c1 | opus | 2026-12-16 | done: Painkiller Jane, 4 units (Neuro-of-the-week folded into the Neuros arc), 42 actions, validator ok |
| fact-p1-b06-c2 | sonnet | 2026-12-16 | done: Painkiller Jane, 5 units (one grouped Neuro-of-the-week unit), 39 actions, validator ok |
| fact-p1-b07-c1 | opus | 2026-12-16 | done: The Lottery as one work, 35 actions, validator ok |
| fact-p1-b07-c2 | sonnet | 2026-12-16 | done: The Lottery as one work (single arc), 20 actions, validator ok |
| fact-p1-b08-c1 | opus | 2026-12-16 | done: Mouse as one arc, 45 actions (c2: 25), validator ok; proposal: social_axis criminality |
| fact-p1-b08-c2 | sonnet | 2026-12-16 | done: Mouse as one arc, 25 actions, validator ok; read only the "Genetic elements" of 13 of 20 episode dossiers |

**Blinding through commit messages (2026-12-16).** Every agent starts with the repository's recent
commit subjects in its context. A commit subject naming a ruling about a trial work (9c90b40d, on
We Need to Talk About Kevin) reached fact-p1-b03-c1; it was in the starting context of all 16 phase-1 facts coders (launched after it), so the Kevin codings of both b03 coders are not blind on scope. From now on, while trial agents run, commit
subjects name no work and no ruling ("trial100: rulings update", "trial100: phase-2 facts").

| conf-p1-b01-A-c1 | opus | 2026-12-16 | done: 9 entries over 5 works |
| conf-p1-b01-A-c2 | opus | 2026-12-16 | done: 12 entries over 5 works |
| conf-p1-b01-B-c1 | opus | 2026-12-16 | done: 12 entries over 5 works |
| conf-p1-b01-B-c2 | opus | 2026-12-16 | done: 15 entries over 5 works |
| conf-p1-b02-A-c1 | opus | 2026-12-16 | done: 13 entries over 5 works |
| conf-p1-b02-A-c2 | opus | 2026-12-16 | done: 13 entries over 5 works |
| conf-p1-b02-B-c1 | opus | 2026-12-16 | done: 15 entries over 5 works |
| conf-p1-b02-B-c2 | opus | 2026-12-16 | done: 14 entries over 5 works |
| conf-p1-b03-A-c1 | opus | 2026-12-16 | done: 9 entries over 5 works |
| conf-p1-b03-A-c2 | opus | 2026-12-16 | done: 8 entries over 5 works |
| conf-p1-b03-B-c1 | opus | 2026-12-16 | done: 10 entries over 5 works |
| conf-p1-b03-B-c2 | opus | 2026-12-16 | done: 9 entries over 5 works |
| conf-p1-b04-A-c1 | opus | 2026-12-16 | done: 4 entries |
| conf-p1-b04-A-c2 | opus | 2026-12-16 | done: 3 entries |
| conf-p1-b04-B-c1 | opus | 2026-12-16 | done: 3 entries |
| conf-p1-b04-B-c2 | opus | 2026-12-16 | done: 3 entries |
| conf-p1-b05-A-c1 | opus | 2026-12-16 | done: 2 entries |
| conf-p1-b05-A-c2 | opus | 2026-12-16 | done: 2 entries |
| conf-p1-b05-B-c1 | opus | 2026-12-16 | done: 2 entries |
| conf-p1-b05-B-c2 | opus | 2026-12-16 | done: 2 entries |
| conf-p1-b06-A-c1 | opus | 2026-12-16 | done: 11 entries |
| conf-p1-b06-A-c2 | opus | 2026-12-16 | done: 14 entries |
| conf-p1-b06-B-c1 | opus | 2026-12-16 | done: 13 entries |
| conf-p1-b06-B-c2 | opus | 2026-12-16 | done: 16 entries |
| conf-p1-b07-A-c1 | opus | 2026-12-16 | done: 5 entries |
| conf-p1-b07-A-c2 | opus | 2026-12-16 | done: 4 entries |
| conf-p1-b07-B-c1 | opus | 2026-12-16 | done: 4 entries |
| conf-p1-b07-B-c2 | opus | 2026-12-16 | done: 4 entries |
| conf-p1-b08-A-c1 | opus | 2026-12-16 | done: 9 entries (read all 20 episode dossiers) |
| conf-p1-b08-A-c2 | opus | 2026-12-16 | done: 9 entries |
| conf-p1-b08-B-c1 | opus | 2026-12-16 | done: 10 entries (read 12 of 20 episode dossiers) |
| conf-p1-b08-B-c2 | opus | 2026-12-16 | done: 8 entries |
| conf-p1-b04-B-adj | opus | 2026-12-16 | done: 3 entries, 2 minor disagreements settled |
| conf-p1-b04-A-adj | opus | 2026-12-16 | done: 3 entries, 4 disagreements settled |
| conf-p1-b05-A-adj | opus | 2026-12-16 | done: 2 entries, 3 field disagreements settled |
| conf-p1-b05-B-adj | opus | 2026-12-16 | done: 2 entries, 2 field disagreements settled |
| conf-p1-b03-A-adj | opus | 2026-12-16 | done: 5 works, 13 disagreements settled; Kevin 0 entries by both |
| conf-p1-b07-A-adj | opus | 2026-12-16 | done: 3 entries, 5 disagreements settled |
| conf-p1-b07-B-adj | opus | 2026-12-16 | done: 4 entries, 2 disagreements settled |
| conf-p1-b02-A-adj | opus | 2026-12-16 | done: 5 works, 18 disagreements settled (7 entries dropped) |
| conf-p1-b08-A-adj | opus | 2026-12-16 | done: 10 entries, 20 disagreements settled |
| conf-p1-b01-A-adj | opus | 2026-12-16 | done: 5 works, 19 disagreements settled |
| conf-p1-b06-A-adj | opus | 2026-12-16 | done: 13 entries, 19 disagreements settled |
| conf-p1-b08-B-adj | opus | 2026-12-16 | done: 8 entries, 10 disagreements settled |
| conf-p1-b02-B-adj | opus | 2026-12-16 | done: 5 works, 22 disagreements settled |
| conf-p1-b06-B-adj | opus | 2026-12-16 | done: 13 entries, 21 disagreements settled |
| conf-p1-b01-B-adj | opus | 2026-12-16 | done: 5 works, 27 disagreements settled, none on codes or centrality |
| conf-p1-b03-B-adj | opus | 2026-12-16 | done: 5 works, 22 disagreements settled; Kevin 0 entries |

| tags-p1-b01-A-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b01-A-c2 | haiku | 2026-12-16 | running |
| tags-p1-b01-B-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b01-B-c2 | haiku | 2026-12-16 | running |
| tags-p1-b02-A-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b02-A-c2 | haiku | 2026-12-16 | running |
| tags-p1-b02-B-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b02-B-c2 | haiku | 2026-12-16 | running |
| tags-p1-b03-A-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b03-A-c2 | haiku | 2026-12-16 | running |
| tags-p1-b03-B-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b03-B-c2 | haiku | 2026-12-16 | running |
| tags-p1-b04-A-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b04-A-c2 | haiku | 2026-12-16 | running |
| tags-p1-b04-B-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b04-B-c2 | haiku | 2026-12-16 | running |
| tags-p1-b05-A-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b05-A-c2 | haiku | 2026-12-16 | running |
| tags-p1-b05-B-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b05-B-c2 | haiku | 2026-12-16 | running |
| tags-p1-b06-A-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b06-A-c2 | haiku | 2026-12-16 | running |
| tags-p1-b06-B-c1 | sonnet | 2026-12-16 | running |
| tags-p1-b06-B-c2 | haiku | 2026-12-16 | running |

| judg-p1-b01-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b01-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b01-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b01-B-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b02-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b02-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b02-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b02-B-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b03-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b03-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b03-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b03-B-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b04-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b04-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b04-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b04-B-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b05-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b05-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b05-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b05-B-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b06-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b06-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b06-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b06-B-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b07-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b07-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b07-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b07-B-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b08-A-c1 | opus | 2026-12-16 | running |
| judg-p1-b08-A-c2 | sonnet | 2026-12-16 | running |
| judg-p1-b08-B-c1 | opus | 2026-12-16 | running |
| judg-p1-b08-B-c2 | sonnet | 2026-12-16 | running |

| fact-p2-b01-c1 | opus | 2026-12-17 | done: 5 works, 57 actions, validator ok |
| fact-p2-b02-c1 | opus | 2026-12-17 | done: 5 works, 60 actions, validator 0 errors, 2 warnings kept |
| fact-p2-b03-c1 | opus | 2026-12-17 | done: 5 works, 67 actions, validator 0 errors, 1 warning kept |
| fact-p2-b04-c1 | opus | 2026-12-17 | done: 5 works, 59 actions, validator ok |
| fact-p2-b05-c1 | opus | 2026-12-17 | done: 5 works, 61 actions, validator ok (read the validator source; harmless) |
| fact-p2-b06-c1 | opus | 2026-12-17 | done: 5 works, 51 actions, validator ok |
| fact-p2-b07-c1 | opus | 2026-12-17 | done: 5 works, 77 actions, validator 0 errors, 1 warning kept (read the validator source) |
| fact-p2-b08-c1 | opus | 2026-12-17 | done: 5 works, 73 actions, validator ok |
| fact-p2-b09-c1 | opus | 2026-12-17 | done: 5 works, 67 actions, validator 0 errors, 1 warning kept |
| fact-p2-b10-c1 | opus | 2026-12-17 | done: 5 works, 74 actions, validator ok (read the validator source; harmless) |
| fact-p2-b11-c1 | opus | 2026-12-17 | done: 5 works, 57 actions, validator ok; found rule 5.7 vs Jurassic Park example conflict |
| fact-p2-b12-c1 | opus | 2026-12-17 | done: 5 works, 69 actions, validator 0 errors, 3 warnings kept |
| fact-p2-b13-c1 | opus | 2026-12-17 | done: 3 works, 51 actions, validator ok; proposals fusion/fused |
| fact-p2-b14-c1 | opus | 2026-12-17 | done: 5 held-out works, 52 actions, validator ok |
| fact-p2-b14-c2 | sonnet | 2026-12-17 | done: 5 held-out works, 34 actions, validator 0 errors, 1 warning kept |
| fact-p2-b15-c1 | opus | 2026-12-17 | done: Gargoyles, 5 units, 59 actions, validator 0 errors, 4 warnings kept |
| fact-p2-b16-c1 | opus | 2026-12-17 | done: Dark Angel, 12 units, 146 actions, validator 0 errors, 6 warnings kept |
| fact-p2-b17-c1 | opus | 2026-12-17 | done: Yasha, 37 actions, validator 0 errors, 2 warnings kept |
| fact-p2-b18-c1 | opus | 2026-12-17 | done: Stargate Atlantis (held-out), 8 units, 121 actions, validator 0 errors, 3 warnings kept; read another agent's file in the shared scratchpad (another work, unused) |
| fact-p2-b18-c2 | sonnet | 2026-12-17 | done: Stargate Atlantis (held-out), 8 units, 82 actions, validator 0 errors, 2 warnings kept |
| fact-p2-b19-c1 | opus | 2026-12-17 | done: Heroes, 6 units, 91 actions, validator ok; proposal technique absorption |
| fact-p2-b20-c1 | opus | 2026-12-17 | done: V, 2 units, 38 actions, validator ok |
| fact-p2-b21-c1 | opus | 2026-12-17 | done: Guilty Crown, 3 units, 49 actions, validator ok |
| fact-p2-b22-c1 | opus | 2026-12-17 | done: Riverdale, 5 units, 51 actions, validator ok |
| fact-p2-b23-c1 | opus | 2026-12-17 | done: Black Lightning, 6 units, 88 actions, validator ok |
| fact-p2-b24-c1 | opus | 2026-12-17 | done: Nemesis, 2 units, 36 actions, validator 0 errors, 2 warnings kept |
| fact-p2-b25-c1 | opus | 2026-12-17 | done: All of Us Are Dead, 31 actions, validator 0 errors, 5 warnings kept (expression on the virus's own acts) |
| fact-p2-b26-c1 | opus | 2026-12-17 | done: Triptych, 2 units, 28 actions, validator ok |
| clarifications-B | opus | 2026-12-17 | done: 31 clarifications, 16 method questions |


Phase 2 conflicts and tags (2026-12-18), after the sheet-B review (compare/clarification_decisions.md; commit 29be3020). Concurrent limit 64: tags b12-b20 wait for free slots.

| agent | model | date | status |
|---|---|---|---|
| conf-p2-b01-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b01-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b02-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b02-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b03-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b03-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b04-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b04-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b05-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b05-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b06-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b06-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b07-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b07-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b08-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b08-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b09-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b09-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b10-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b10-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b11-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b11-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b12-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b12-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b13-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b13-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b14-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b14-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b15-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b15-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b16-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b16-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b17-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b17-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b18-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b18-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b19-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b19-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b20-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b20-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b21-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b21-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b22-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b22-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b23-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b23-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b24-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b24-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b25-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b25-chosen-c2 | opus | 2026-12-18 | launched |
| conf-p2-b26-chosen-c1 | opus | 2026-12-18 | launched |
| conf-p2-b26-chosen-c2 | opus | 2026-12-18 | launched |
| tags-p2-b01-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b02-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b03-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b04-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b05-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b06-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b07-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b08-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b08-chosen-c2 | haiku | 2026-12-18 | launched |
| tags-p2-b09-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b10-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b11-chosen-c1 | sonnet | 2026-12-18 | launched |
| tags-p2-b12-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b12-chosen-c2 | haiku | 2026-12-18 | launched when a slot freed |
| tags-p2-b13-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b14-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b15-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b16-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b17-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b18-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b19-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| tags-p2-b20-chosen-c1 | sonnet | 2026-12-18 | launched when a slot freed |
| sheet fix | | 2026-12-18 | conflicts §6.1 'two goods in one act' aligned with K7 (ruling 8) mid-run; affects adjudicators launched after this line |

## Phase 2: conflicts revision and team test (2026-12-18)

- After the curator's decisions 11–19 (compare/clarification_decisions.md), the 26 settled codings are revised to the new rules: `uv run code/run_passes.py revise --trial runs/codification/trial100 --stage conflicts --phase 2` renders `conf-p2-bNN-chosen-rev` (Opus, prompts/conflicts_reviser.md); output in `conflicts/B/conf-p2-bNN-chosen-rev/`. All 26 launched. After `approve-revision`, the judgements read the revised codings.
- Team test (team_test.py): two independent teams (T1, T2), each two analysts (a1 Opus, a2 Sonnet) and an adjudicator (Opus), on batches b08 and b14 (10 works), with the revised sheet. The 8 analysts launched; the 4 adjudicators (`team_test/rendered/team-Tx-bNN-adj.md`) go once their two analysts finish. Then `uv run runs/codification/trial100/team_test.py compare`.

## Phase 2: judgements (2026-12-18)

Curator approved the revised conflicts (revision plus re-check of rule-1 merges under decision 21:
62 merges re-checked, 42 restored, 20 kept; entries 524 settled → 465 revised → 507 final) and
the conflicts stage. Following the team test, phase-2 judgements use two Opus analysts per batch
and an Opus adjudicator (`prompts/judgements_adjudicator.md`); phase-1 judgements keep their
recorded models (Opus, Sonnet). Plan regenerated: only the phase-2 judgements agents changed.
Launched the 52 analysts (`judg-p2-bNN-chosen-c1`, `-c2`, all Opus); the 26 adjudicators
(`judg-p2-bNN-chosen-adj`) render once both analysts of a batch are done.
All 52 analysts and 26 adjudicators finished (adjudicators launched only after both analysts of
a batch reported). 240 files valid. Analysts' agreement (compare/judgements_p2/, script
compare_judgements_p2.py): elements α 0.94, directions 0.92, portrayal 0.89 (121 of 131 portrayal
values, whole works and units, the same), intervention outcome 0.86. 848 adjudication records.
Settled whole-work portrayal: 50 negative, 16 mixed, 8 positive, 6 neutral. Heroes: both analysts
read about 15 of 77 episode dossiers.

## Revision pass and phase-1 redo (2026-12-18)

Curator: finish the long-series fix, revise the phase-2 judgements for decisions 22–24, redo the 20
phase-1 works on the current sheet B with the phase-2 team, then freeze the sheets (later problems
batched), run the derivations, and do a ten-work validity check.
- Phase-2 judgements revision: `uv run code/run_passes.py revise --trial runs/codification/trial100 --stage judgements --phase 2`
  (template `prompts/judgements_reviser.md`; outputs `judgements/B/judg-p2-bNN-chosen-rev/`). Batch
  b19 (Heroes only) not launched: `heroes_split/` replaces it.
- Phase-1 redo: new track `chosen` for phase-1 conflicts and judgements (two Opus analysts and an
  adjudicator; `conf-p1-bNN-chosen-*`, `judg-p1-bNN-chosen-*`), on the phase-1 facts (coder 1).
  The old A/B phase-1 codings stay for the sheet comparison.

### Phase-1 redo finished (2026-12-18)

All 8 phase-1 batches redone on the "chosen" track: conflicts (two analysts and an adjudicator,
current sheet B) and judgements (two analysts and an adjudicator), all Opus. Driver check: 180
conflicts and 140 judgements files valid. Derivation check on the 20 settled works: 2 errors, both
known (Kevin has no genetic thread, so its reading is `not_applicable`; one carry-over-table gap in
Mouse, listed in `compare/pending_problems.md` T5). Comparison with the first phase-1 coding:
`compare/p1_redo_portrayal.md` (`compare_p1_redo.py`): the settled portrayal differs from both first
analysts in 1 of 27 rows (Kevin: neutral → no genetic thread); where the first analysts split, the
redo settles on one of their two values. Phase-2 judgements revision approved; Heroes is taken from
`heroes_split/r26` (state `replaced_works`).

### Sheets frozen (2026-12-18)

Curator's agreement: after the revision pass the sheets (`docs/agent_docs/sheets/`) are frozen. New
problems go to `compare/pending_problems.md` and are brought to the curator as one batch, then
applied together. Frozen text: git tag `sheets-frozen-trial100`.

## Derivations (2026-12-18)

`uv run runs/codification/trial100/derive_all.py` derives all 100 settled works (phase 1 chosen-adj,
phase 2 -rev, Heroes from heroes_split/r26) into `derived/` (summary in `derived/summary.md`).
6 works report check errors, all known (pending T5, and Kevin's no-genetic-thread reading).
Overall portrayal: 64 negative, 21 mixed, 8 positive, 6 neutral, 1 not applicable; 7 works below
high confidence. Derived tags (`derive_tags.py` on the settled facts and conflicts, `derived/tags/`)
calibrated against the hand tags by `calibrate_tags.py` (`derived/tags_calibration.md`): weak for
several tags; brought to the curator as pending item 16.

## Second revision batch (2026-12-18; decisions 27-30)

15 revisers (`batch2.py`, `prompts/batch2.md`, outputs `batch2/batch2-bNN/`) applied decisions 27-29
to all 100 settled judgements and settled 226 tag cases (rule vs hand disagreements and hand ties;
decision 30). `derive_all.py --batch2` → `derived_b2/`: same 6 works with the known check errors;
no derived portrayal changed; practitioners fewer in Wounded (2→0), The Lottery (7→6), Spermicide
(5→4). Analyst outcome changes: Sexmission intervention outcome mixed→negative (decision 28),
Wounded positive→neutral (decision 29). Main acts restored as unmarked in 10 works. Tags: the rule
was overruled in most settled cases (genetic_discrimination 25, hereditary_disease 15, mutants 14,
human_experimentation 14). `eugenic_enhancement` missing from 9 phase-1 hand files: coded by
`batch2-eugenh`.

## Third revision batch and final derivations (2026-12-18)

Decision 31 (ordinary medicine) applied by 7 revisers to the 27 works with a `biologic`-only act, plus
Dune (curator: negative) and Heroes (decision 27). Validator and derivation now treat a
create/transmit/modify coded `not_applicable` as non-genetic. Curator's ten-work corrections applied by
`apply_check10.py` (batch3/curator/). `derive_all.py --batch3` → `derived_final/` (68 negative,
18 mixed, 7 neutral, 6 positive, 1 not applicable); final tags in `derived_final/tags_settled/`.
Report: `report.md`.

## Cleanup (2026-12-18)

`batch4-b01` (opus): leftover ordinary cures (Heroes 17, 97; Omega Man 5, 11) and the Virus and
Lottery scientist records. `batch4-b02` (opus): the nine check-gap judgements. Checker fix: an
element on both poles of an MT carries `contested` (sheet B §4). `derive_all.py --batch3` overlays
`batch4/`; only Kevin's reading is flagged; no portrayal changed. Kevin out of scope (entry patch,
curator ruling of 2026-12-16 confirmed). Curator reviewing the six positive works one by one:
Brilliant kept positive.

## Closed (2026-12-18)

Curator reviewed the positive works and storylines (decision 32 added); trial closed and moved to
`runs/archive/codification_trial100/` (absolute links made relative). Findings: `report.md`.
