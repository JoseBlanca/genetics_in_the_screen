# E-series feedback (Stargate SG-1, tt0118480)

Time: about 3 hours of agent work for the one series (one series file plus 25 episode dossiers). Roughly: 20 min finding the episodes (dialogue search across 213 files, season pages), 2 h 15 min writing the 25 episode dossiers (about 5 min each: read fandom plot, search the dialogue, write), 25 min the series file and checks.

## What slowed me down or did not fit

1. **Scale of a long series.** The brief says "one or two series" per agent, but SG-1 alone produced 25 episode dossiers at the cap, each with a 300–800-word synopsis. That is the work of five film batches. For a 200-episode series the per-batch unit should be the episode, not the series (e.g. "about five films or episodes, or one series with up to ~8 genetic episodes; split longer series across agents by arc").
2. **The 25-dossier cap forced judgement on thin episodes.** I filled exactly 25; some arc episodes are barely genetic ("Secrets", "Maternal Instinct": the Harcesis premise only; "Covenant": the clone is one plot device; "Uninvited": a DNA-altering parasite in a monster hunt). The brief does not say whether an arc's weakly genetic episodes still each need a full dossier. I did write them, because the brief says arc episodes get "their own dossiers"; a curator rule ("an arc episode where genetics is only the premise gets a short dossier or none") would save time.
3. **Episode dossier template has no "Dialogue wanted" line** and no "Corrections" section; the series template has both. I added a "Dialogue wanted" line in the first few episode files and then dropped it. Decide one way.
4. **Citation labels across folders.** Episode sources live in `works/sources/<episode_id>/` and series sources in `works/sources/tt0118480/`, so the labels collide (`enrich_1` exists in both). I wrote `[series enrich_5]` in episode files and `[enrich_1 of tt0709045]` / `[dialogue: tt0709157]` in the series file. The brief should fix a convention for cross-folder labels.
5. **`[dialogue]` label in a series file** needs the episode id; I used `[dialogue: <episode id>]`. Worth stating in the brief.
6. **Recurring scientists in the series file.** The brief says "the scientists of the story, not every character", but in SG-1 every regular does science (Carter, Fraiser, Lam, Lee, Jonas, Daniel). I limited the series block to those who appear in the genetic stories and to the alien geneticists; Daniel got no block (archaeologist). This is a judgement call the brief leaves open.
7. **Episode-level "Framing and tone"** usually had nothing sourced (fandom plot pages don't characterise tone; only episodes with their own Wikipedia article have reviews). Most of my entries say "Not stated in the sources". Fine under the rules, but expect it to be empty for most episodes unless reviews are fetched, which would double the time.

## Tool problems
- `uv run code/subtitle_corpus.py get tt0118480` (the series id) printed `cache/opus/texts/tt0118480.txt.gz (read with zcat)` — the file exists, but on macOS plain `zcat file.gz` fails ("can't stat ... .gz.Z"); `gzcat` or `zcat < file` works. The brief and the tool's message should say `gzcat` (or `zcat <`).
- `enrich_context.py --episodes` marks every episode "dialogue" (all in OPUS), so it gives no signal; a per-episode count of genetic-term hits in that listing would have replaced my own search script.
- Mislabelled OPUS files: `tt0709059` ("Cold Lazarus") contains "Rite of Passage" (twice); `tt0709052` ("Brief Candle") and `tt0709185` ("The Enemy Within") contain a season-8 "New Order" line. `enrich_context.py` cannot flag this; the dialogue check catches it only for files one actually reads.
- Many SG-1 subtitle files are Title Case or ALL CAPS without speaker labels, so most quotes are "unlabelled" or attributed by scene. The fandom pages' "Notable quotes" sections have speaker labels and helped for Covenant and Unending; worth naming in the brief as a way to label speakers.

## Things I doubt
- The cached series dossier's dialogue cites `data/dossiers/tt07xxxxx.md` episode dossiers that no longer exist. I listed it as a correction; the session may want to fix the citations rather than leave them flagged.
- Fandom character pages mix TV, novels and the role-playing game (Nirrti's cloned Jaffa, the Tok'ra "harcesis gene"). I left out claims without a TV episode reference; the brief could say "TV episodes only" for franchise wikis.
- "Resurrection": the dossier says Anna "kills him and herself"; my sources only say both were found dead after shots. Flagged, not certain the dossier is wrong.
- "Flesh and Blood": fandom says Adria is named after Vala's stepmother; the subtitle line has Vala tell Adria it was her mother's name. Recorded both.
- My search ranked episodes by term hits; a genetic story told without those words (e.g. "Hathor") could be missed. I did not read the zero-hit episodes' pages.

## Sources thin
None of the 25 episodes lacked a usable source: the stargate.fandom.com episode pages all fetched through `webget.py` (no 403s) and every episode's OPUS file matched except the noted mislabels.
