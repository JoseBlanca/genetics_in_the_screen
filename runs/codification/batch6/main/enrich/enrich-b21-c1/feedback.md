# enrich-b21-c1: feedback

One title: tt0429422, ReGenesis (2004), a Canadian series of 52 episodes in four seasons.

Written: `works/dossiers/tt0429422.enrichment.md` and 48 episode dossiers in
`works/dossiers/episodes/`. Four episodes got none (2.3, 4.2, 4.6, 4.7): in each, genetics is
mentioned and dropped, and the episode begins and ends no arc. Pages fetched: 6 for the series
(`works/sources/tt0429422/enrich_1..6.txt`), 2 for episode 1.2 and 1 for the finale.

Time: about 75 minutes, most of it in seven helper forks of five to eight episodes each, which read
the dialogue and wrote the episode dossiers in parallel; I checked their sections, labels and quotes
mechanically afterwards, wrote 1.7 myself, and wrote the series file.

## What was unclear or did not fit

- **The dossier count for a series with a genetic premise.** The brief's rule (a dossier when a
  genetic act or claim drives at least one scene, plus the first and last episode of each arc) gives
  48 of 52 here, far above anything in batch 2. That looks right for this series — it is a procedural
  about a genetics laboratory, and nearly every episode has a case built on a gene, a sequence or an
  engineered organism — but the curator may want to know the cost before it is repeated: the dossiers
  of this one series are about 300 kB. Nothing in the brief caps it ("There is no cap"), so I did not
  cap it.
- **The quote limit across a series.** "About 25 quoted lines per film or episode" is clear per
  episode, but the series file also quotes, and the same line can appear in both. I kept the series
  file to recurring lines not already carrying an episode's story, and checked every quote in it
  against the dialogue file of the episode named in its label.
- **Two-line quotes.** The brief allows at most two consecutive lines. Subtitle files break a single
  sentence across lines constantly, so "two lines" is often half a sentence. I counted a joined pair
  as two lines, which is the strict reading.
- **Labels when an episode has its own fetched sources.** The brief's rule (`[series enrich_5]` in an
  episode dossier, `[<episode_id> enrich_1]` in the series file) works, but most episode dossiers here
  use only series sources plus dialogue, so the plain-label case almost never arises; the two
  episodes with their own pages (1.2, 4.13) use plain labels for them, as the brief says.

## Sources

Not thin, with one exception. The three Wikipedia articles cached for the series are short and have
no plot detail; the episode-by-episode synopses came from the Wikipedia episode list (which credits
the show's own dead site), TVmaze and TheTVDB, and the dialogue of 51 episodes is in the OPUS corpus.
No fan wiki exists for this series, and the alternate reality game material is gone from the web.

The exception is **3.10 "Unbearable"**: the file under its id is a second transcription of 3.9, so
there is no dialogue for it. Its dossier rests on two episode guides, which do not mention its
genetic storyline at all, and on one personal blog that quotes the scene from memory. It is the one
episode in this title whose dossier should be treated as weak evidence.

## Left undone: the quote count of four season 4 dossiers

Checked mechanically, every dossier has its eight sections and every dialogue quote is verbatim in
the right file. But six of the season 4 files quote more than the brief's "about 25 quoted lines".
Two were brought down (4.8 to 22, 4.9 to 26); the other four are still over and need trimming by
paraphrase:

| Episode | File | Quoted lines, roughly |
|---|---|---|
| 4.10 "What It Feels Like" | tt1229316.md | 35 |
| 4.11 "Bloodless" | tt1229313.md | 27 |
| 4.12 "The Sounds of Science" | tt1229314.md | 34 |
| 4.13 "The Truth" | tt1229315.md | 44 |

The agent doing this work was stopped by the model's safeguards, which flagged the material (these
episodes turn on engineering a virus and on human cloning), and the same safeguards cover the
session that was driving it, so it was left for the curator rather than worked around. The files are
whole and usable as they stand; only the amount quoted is over the limit.

## Dialogue verdicts, for the session to apply

- `cache/opus/texts/tt0943747.txt.gz` (3.10 "Unbearable"): **does not match**. It is 3.9 "Let It
  Burn" (Robbie McCain, the Fugo balloons, Turnbull's first consultation), a different transcription
  from the file under tt0900881.
- `cache/opus/texts/tt0683338.txt.gz` (1.1 "Baby Bomb"): matches, and also contains 1.2 "Spare
  Parts", which is not in the corpus. 1.2's dossier quotes it under the brief's "filed under" rule.
- `cache/opus/texts/tt1002507.txt.gz` (3.1): matches, and also contains 3.2, which has its own
  matching file.
- `cache/opus/texts/tt1202130.txt.gz` (4.5): matches on names, but is badly damaged by OCR; a cleaner
  copy would be worth fetching.
- The other 47 match.

## Questions for the curator

Five episodes where I decided one way and could reasonably have decided the other. All five have a
dossier; none of them would change an arc's start or end if dropped.

- **1.9 "The Secret War"** — a haemophilia cluster in a Mexican village next to a GMO laboratory. The
  hereditary explanation is raised and excluded; the genetic cause is found in the next episode. Kept
  because the Mexico arc starts here.
- **2.4 "Dim & Dimmer"** — Jill turns an unsanctioned Korean stem cell line into insulin-producing
  cells. Cell culture, with no gene altered, but it starts the arc that runs to the end of season 2.
- **2.8 "Haze"** — two scientists are watched because they bought viral DNA; the main plot is the
  chemistry of a cloud over Mexico City. The purchases drive the suspicion, but no gene is read or
  changed.
- **3.6 "Phantoms"** — the genetics (a two-plasmid resistant strain, deleted regulatory genes)
  arrives only in the last quarter; the rest is mercury contamination and phantom limb pain.
- **4.5 "Suspicious Minds"** — none of its three plots is genetic; it is here only as the last
  episode of the engineered hepatitis C arc, where Wes leaves for an RNA-inhibitor trial.

And one of the four I left without a dossier is close: **4.7 "Hearts and Minds"**, where "Maybe their
genetic makeup affects the body's response to Lefelin" is offered as a hypothesis and abandoned
within the episode; the deaths turn out to be Chagas disease.

One point of substance for the rubric rather than for the episode list: the series repeatedly puts a
genetic claim about behaviour into a public setting — addiction argued at a bail hearing (2.10,
3.3–3.5), a gene for sexual preference with a patent for a drug to suppress it (2.9) — and then has
characters dispute it ("We're not just genes!"). If the codings have a place for genetic claims about
behaviour being contested on screen, this title is a dense case.
