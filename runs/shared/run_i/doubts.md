# Doubts of this run

## Two works whose dialogue file is another work's (26 Dec 2026, open: for the curator)
- **tt0884193, Short Time (2006, a 4-minute short).** The text filed under this id is the South Korean feature *Lee Dae-ro Can't Die* (2005, tt0479697).
  The work was chosen by reading that text. The dossier written here is of the short, and says only what identifies it.
- **tt0508899, Little Lost Lamb (Alien Nation 1x02).** The text filed under this id is the series' feature-length pilot (1989): IMDb has it as tt0096783
  (television film, 102 min) and seemingly also as tt15761998 (episode 1x00). The work was chosen by reading that text. The dossier is of the episode.
- Proposed: code the works that were read and chosen, under their right ids, with new evidence. Until decided, no scope batch with either is launched.

## Scope (26 Dec 2026)
- 16 of 18 differences settled by the session, with reasons in `scope/rulings.json`. tt0508899 and tt0884193 were taken out of the scope batches b09 and b10 (in
  `state.json`) so that the other eight works could go on; they get a batch of their own once decided.
- Open, for the curator: **tt0106421 Black Jack: The Movie** (does the virus in the company's drug count as genetics?) and **tt1363468 Zenith** (is "keeping the genes
  pure" within one family eugenics, or a passing remark?).
- Sheet, for after the coding: a mind field and `medical_research` for a drug that acts on the mind (tt0083849, tt28526239) had to be read as two acts.
- The eight works that waited are scoped: 3 of their 4 differences settled by the session. Open, for the curator: **tt0742251 Cradle of the Deep** (making living
  matter from chemical elements: genetic, or medical research?).

## The curator's answers (26 Dec 2026)
- The two misfiled works are replaced by the ones that were read: tt0884193 -> **tt0479697** Lee Dae-ro Can't Die (2005); tt0508899 -> **tt0096783** Alien Nation, the pilot
  (1989). Changed in this run's `works.json` and `state.json`; their dialogue was copied to the right ids in `cache/opus/texts/`. **To do by the first session:** the
  same ids in the selection's files.
- Black Jack: genetics (central) and eugenics. Zenith: genetics only. Cradle of the Deep: medical research, central, no genetics.
- **Young Frankenstein (tt0072431):** making a being from corpses is not genetics, and the brain "transference" is not psychiatry. The sheets say the first
  (`scope_check.md` section 2, `facts.md` sections 2.1 and 5.4, `enrich_dossiers.md`). Boltneck (tt0164192) was scoped by the same rule. Open: how to code
  both, and the sheets' line.
- **Settled (curator, 26 Dec):** both films are medical research, central; the sheets were corrected (CHANGES.md section 7). The scope checkers had worked with the old line; no other
  work of this run depends on it. In the two films' dossiers and enrichment only the field labels were changed.
- Scope settled, 99 of 99 in full (26 Dec 2026). For the session at the end: works where the field each was drawn for is only a mention or absent in the settled scope are
  tt0275501, tt0096783, tt0706806, tt0762085, tt1054832, tt3105254.

## End of the run (26 Dec 2026)
- 99 works settled in `runs/shared/codings/`; every stage done, no failed agent in the chain. About 48.6 million tokens.
- Five works revised (tt0079339, tt0101937, tt0133162, tt0275501, tt1560356): how their entries were cited; no value changed. The cause is the one found in `run_h`:
  `judgements.md` §2-§3 and §4 disagree on what a WK entry carries to the participants cited in its poles. For the sheets, when unfrozen.
- The two coders gave the same portrayal in 168 of 174 (work and field); the other 6 differ by one step, none positive against negative.
- Rule questions raised by the adjudicators, for after both halves (nothing changed by hand, decision 14):
  - tt0818418 The Thin White Line: does a conscientious researcher make mixed a research shown only as dangerous? Coded negative. Close to decision 14, point 4.
  - tt1704300 Covert One: the outcome is negative because the cure only answers what the same company caused (decision 14, point 2), but the portrayal is mixed because
    the hero is a good researcher in the same field.
- `codify.py settle` ignores `--dry-run` and settles at once (here nothing earlier was overwritten). To fix or refuse when the code is unfrozen.
- `meta.json` of these works says "90aca2e8 ... with uncommitted changes": the sheets' correction of CHANGES.md section 7 was not committed yet.
- Genetics works coded with the old rule on corpses (*Flesh for Frankenstein*): open, decision 15.
