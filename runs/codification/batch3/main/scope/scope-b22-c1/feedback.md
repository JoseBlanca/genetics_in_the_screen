# Feedback, scope-b22-c1

## Unclear rules
- tt0374454, `eugenics`: "breeding programmes (also for a single heir)" does not say whether a
  programme run by a non-human to revive its own species counts. I counted it (episode 11: "the aim
  was to breed them and produce a pure mutant").
- tt0374454, `nature_nurture`: "alien by birth or human in spirit" (episode 13) is close to the
  "inherited identity" of the rules, but upbringing is not named as the other side. I left it out.

## Dossier
- Enough to decide the scope, but it uses the dialogue of episode 5 only. All 13 episodes have
  dialogue in `cache/opus/texts/`, and episode 11 (tt0920303) holds the fullest genetic explanation:
  "manipulating human genetic codes", the breeding aim, "through genetic engineering, a female alien
  was created", and the virus that destroys Runa's genes. Episode 6 (tt0918055) says that the
  Flickers "were made from Runa's cells". The dossier would gain from both.
- No enrichment file or episode dossiers exist.

## Procedure
- `enrich_context.py <id> --episodes` says only "dialogue" for each episode and gives no path; run on
  an episode id it answers "no entry". I found the files by name in `cache/opus/texts/`, and read the
  path pattern in the script itself (a search in `code/enrich_context.py`, a file outside my list).

## Time
- tt0374454: not measured.
