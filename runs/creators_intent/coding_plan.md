# Coding the 33 hand-picked works: plan

Written 2026-12-25, before any of them is coded. Not for coders. **Waiting for the curator's approval; nothing has been started.**

**Aim.** Code the works in full, blind, and compare the codings with what their creators declared. The comparison is fixed here so that it cannot be
fitted to the results.

## Works
The 34 reserved in `runs/codification/coordination.md` without *The Titan* (tt4986098: its creators say nothing on genetics): 30 films and 3 series
(*Biohackers*, *The One*, *Y: The Last Man*). None has been coded; 8 have no site rating either. The coder sheets name none of them.

## How they are coded
1. **When:** after the medical works (the curator, 24 Dec), by the second session.
2. **Rules:** the genetics sheets used for batches 4 to 6 (`docs/agent_docs/`), not the new shared ones, so that the works are measured like the
   other genetics works.
3. **Folder:** `runs/codification/batch_h/`, a neutral name, since coders see the path. Copy batch 4's `prepare_run.sh` and use its launcher; set up with
   `codify.py init` from the list of 33.
4. **Stages, coders and checks:** as in batch 4. Seven works (20%) get the second facts coder and tagger: 6 films and 1 series, drawn at random with a recorded seed.
5. **Dialogue:** 29 works have it already. Look in the local corpus for the episodes of the 3 series; *The Gardener of God* has none so far.
6. **Kept apart:** hand-picked works have no chance of selection, so they never enter percentages or weighted results with the random batches. The analysis
   scripts must leave out works whose `meta.json` has `run` = `runs/codification/batch_h/main`.

## Keeping the creators' words away from the coders
- Coders are launched as separate sessions, without this session's messages or the project memory, and do not open this folder.
- **Two dossiers already hold creators' statements:** *Jurassic World* (Trevorrow: the new dinosaur stands for corporate excess) and *Vesper* (the directors
  wanted a note of hope). A search by keywords found no other on what the work means; the search is not exhaustive.
- Dossiers are never edited, so a line is added to this set's prompts only (the rendered files, not the templates). Enrichment: "Do not use or
  copy what the makers have said about the work, in interviews, press notes or production sections." All later stages: "Set aside any statement of the makers
  quoted in the dossier; judge by the work."
- After the enrichment, and before any later stage, the session searches the new files for such statements and has them removed.
- The result is given with and without *Jurassic World* and *Vesper*.

## The comparison, fixed in advance
**Comparable: 17 works**, where a creator judges the genetics shown, or its use. The other **16 count as "no evidence of intention"**, neither for nor against us.

| Creators' view | Works |
|---|---|
| positive (2) | *The Gardener of God*, *Living Proof* (producers only) |
| mixed (11) | *Jurassic World*, *Rise of the Planet of the Apes*, *The Skin I Live In*, *Biohackers*, *The Twilight of the Golds* (playwright), *Vesper*, *Replicas* (producers only), *Rampage*, *Anya*, *The Bourne Legacy*, *Little Joe* |
| negative (4) | *Mimic*, *The German Doctor*, *Percy vs Goliath*, *The One* (novelist) |

1. **Main question:** is the coded portrayal the same as the creators' view? The coders' sheet asks for the portrayal "from its creators' view", so this
   tests it directly. Reported as counts: same, one step apart (one of the two is mixed or neutral), opposite.
2. **Second question:** do we code negative where the creators are mixed? With the site ratings this happened in 5 of these works (*Jurassic World*, *Rise of the Planet of the
   Apes*, *The Skin I Live In*, *Biohackers*, *The Twilight of the Golds*) and the reverse in none.
3. **Third question, for the works that differ:** does the coding, like the creators, condemn the people or institutions and not the genetic practice? Two new
   blind agents answer it from the settled judgements, without seeing the creators' view.

**What each result would mean.** If the five come out mixed, the gap came from the simpler site ratings. If they stay negative and the coding puts the blame on people, both agree
on the blame and differ on what counts as a negative portrayal: a question of definition for the curator. If the coding blames the science itself where the creators do
not, those works are reread one by one. No coding is changed to match an interview.

**Limits.** 17 hand-picked works give examples, not a rate. The creators' labels and the coding both come from agents of the same model. Which works are comparable
is the main session's reading.

## Cost
Batch 4 used 80 million new tokens for 98 works, so about 27 million here, and took about nine and a half hours, waits included; batch 2 (63 million) was about 27% of a week's limit, so this is about 12%. A third of the works should take less,
but not a third, because the stages follow one another.
