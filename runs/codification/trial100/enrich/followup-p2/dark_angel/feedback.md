# Dark Angel follow-up (tt0204993): feedback

## What I wrote
- 17 new episode dossiers in `works/dossiers/episodes/`. These are all the episodes listed "no dossier yet", Shorties in Love and Some Assembly Required included: tt0554566, tt0554559, tt0554562, tt0554586, tt0554560, tt0554577, tt0554596, tt0554581, tt0554563, tt0554597, tt0554575, tt0554565, tt0554598, tt0554564, tt0554583, tt0554574, tt0554568. All 42 episodes now have a dossier. The series has no compilations or recaps.
- Each dossier has the 8 sections, and each runs to 1,000–1,750 words.
- Changes to `works/dossiers/tt0204993.enrichment.md`:
  - the intro and the table, with every episode now linked;
  - 411 on the DL, Blah Blah Woof Woof and Some Assembly Required moved into the Manticore arc;
  - Gill Girl and Borrowed Time moved into the Logan virus arc;
  - Dawg Day Afternoon moved into the Breeding cult and Freaks in public arcs, and Boo into Freaks in public;
  - additions to four arc paragraphs;
  - Berrisford, the Borrowed Time scientist and Synthedyne added under "scientists of single episodes";
  - four lines added to the quotes;
  - Uncertainties updated (dialogue files, virus called a "retrovirus", clone or twin, Shorties in Love), and C.R.E.A.M. added to "Dialogue wanted".
- The existing 25 episode dossiers were not touched. A copy of the series file before my edits is in `scratch/series_before.md`.

## Minutes
About 12 minutes in all. Three helper forks wrote the dossiers in parallel, in 4–5 minutes each, from `scratch/episode_brief.md` (the earlier sub-brief plus follow-up additions).

## Checks
- A script (`scratch/checkq.py`) checked every quoted string on lines citing dialogue against the dialogue files and the review.
- Most strings it flagged were artefacts of how it matched quotation marks, or quotes from the review or Wikipedia, which I verified in those sources. It also caught three real misquotes, which I fixed:
  - Gill Girl: Alec says "wanna study her first", not "will wanna study her first".
  - Shorties in Love: "taken care of" had no source. It is now the review's "take care" of her.
  - I and I Am a Camera: the toast line was missing "was".
- I re-checked the dialogue verdicts by guest names and plot devices; all are consistent.
- `validate.py` passes.

## Problems: mislabelled dialogue
Four more episode files hold another episode's dialogue, beyond the eight the first agent found:
- C.R.E.A.M.'s file holds Flushed, and no file holds C.R.E.A.M. It is added to "Dialogue wanted".
- Blah Blah Woof Woof's file holds Cold Comfort.
- Art Attack's file holds Red.
- Shorties in Love's file holds Haven, as does Haven's own file.

Following the sub-brief, a helper whose episode's own file did not match was allowed to quote from another file that does match the episode. That file's id is named in the label:
- Art Attack is quoted from the file under Rising (tt0554594).
- Shorties in Love is quoted from the file under Pollo Loco (tt0554589).
- Blah Blah Woof Woof is quoted from lines 1–636 of the series file `works/sources/tt0204993/dialogue/opus_en.txt`, labelled `[series dialogue]`. Reward posters, the transfusion and Canada match this episode.

## Questions for the curator
1. **Quoting from another id's file.** Is it acceptable to quote an episode from a file filed under another id (or from the series file), once that file has been checked against the episode? It affects Art Attack, Shorties in Love and Blah Blah Woof Woof. If not, those quotes should be cut. Either way, the session could reassign these files when it applies the verdicts.
2. **Shorties in Love (S1E15).** A pharmaceutical company, Synthedyne, tests a "designer disease" (AN918) on prisoners, Cindy's ex-girlfriend among them. No source says the agent is genetically engineered; only the reviewer calls it a bioweapon. I gave it a dossier because the premise is genetic, and filed the experiment under "Science or medicine that is not genetics".
3. **Some Assembly Required (S2E7).** Zack, rebuilt with cybernetics and nanotech, is not genetic in itself. I put it in the Manticore arc because Logan calls him "A genetically-engineered soldier with cutting-edge cybernetics".
