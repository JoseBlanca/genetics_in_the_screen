# Psychiatrists and psychologists: hand-off (not for coders)

Written 28 Dec 2026 by the second session, which stops here at the curator's request. The two lists are drawn and read; **nothing is coded and
no run is set up**. Decision 1 below comes first, because it can change the list.

**Update, 29 Dec 2026:** the psychiatrists' list is coded and settled (`runs/shared/run_r` and `run_s`, set up by `coding/make_batch.py`); what happened and what is open is in
`runs/shared/run_r/doubts.md`. No trial was made first. Two works of `lists.json` were replaced, so the weights of the psychiatrists' central works of 1990-2009 have to be worked out again.
The psychologists' list is not coded: decision 1 is still open. *From Beyond* 2006 (tt0865892), in that list too, has the subtitles of the 1986 film. The other works that are in both lists are already coded.

**Update, 30 Dec 2026:** the curator took decision 1 as recommended, so the psychologists' list is now `psychologists.json` (90 works, short before 1990), and not the one in `lists.json`. All 90 are coded or
settled: 84 in `runs/shared/run_u`, 2 out, and 4 coded before in `run_r` and `run_s`. Open points: `runs/shared/run_u/doubts.md`. What follows is kept as it was written.

## Read first

`runs/medical/decisions.md` (17 is this search; 13 to 16 are the rules in force), `runs/shared/sheets/CHANGES.md`, `runs/codification/coordination.md`,
`runs/shared/run_l/doubts.md` (the last batch coded, as an example of what comes up).

## The lists

`lists.md` to read, `lists.json` for programs. 100 psychiatrists' works and 100 psychologists' works, 61 central and 39 relevant in each, all periods complete;
11 are in both, so 189 different works. `therapists` holds 105 works where the profession is never stated, as they were found in the places looked at (11 of them are also in a list).
Places looked at: 100, 420, 500 and 400 of the four periods. Each work has its chance of being drawn and its weight.

- Films 79 and 80, the rest episodes. All have their dialogue in `cache/dialogues/`. Only 3 have an entry in `works/entries/`.
- Already coded with the shared rules, not to be coded again: tt0083849 (`runs/shared/run_i`). So 188 to code.
- Coded with the old genetics rules only, to be coded with the shared ones: tt0114746, tt0223154, tt1159984.

## For the curator to decide

1. **Is the second list about psychologists, or about psychology whoever does it?** Under the sheet's definition any experiment on people's minds is psychology. Of the 100 works, 60 have a
   psychologist, psychoanalyst, counsellor or therapist doing it; in 18 it is a psychiatrist who experiments (*Bad Dreams*, where a doctor secretly switches his patients'
   drugs to prove his theory of suicide); in 22 it is somebody else (*Pygmalion*, where a teacher of speech remakes a flower seller for a bet; *Mindbender*, where a doctor breaks a man
   down to make an assassin).
   Recommendation: only works where one of those professions does it, with the experiments of others kept as a list of their own. As it is, the list
   would say of psychologists what the stories say of mad scientists and psychiatrists. The price: the list would be short of old central works. Settled works of
   that kind found in the places looked at (`count_professions.py`), against the number wanted:

   | period | central | relevant |
   |---|---|---|
   | before 1960 | 0 of 2 | 4 of 1 |
   | 1960-1989 | 5 of 17 | 5 of 10 |
   | 1990-2009 | 19 of 21 | 16 of 14 |
   | 2010 on | 20 of 21 | 13 of 14 |

   Some works still undecided could add to these. From 1990 on a little more reading should be enough; before 1990 the list would probably stay short.
2. **"Therapist" and nothing more.** The curator keeps these works out of both lists, but the coders' sheets put such a person in psychology. Recommendation: leave the
   sheets as they are; the coding records the profession as not stated, so these people can be set apart in the analysis.

## If more works have to be read

The next places are ready: `sample.tsv` and `qwen_mind.jsonl` go to 560, 800 and 500 in the last three periods (`extend_sample.py` joined them).
1. If decision 1 is yes, `mind_list.py` has to ask for the profession in the psychologists' list (a kind drives the story only when one of those professions does it), with its test.
2. `uv run runs/mind/make_reading.py 100 560 800 500 --dry-run`, then without `--dry-run`. The last two periods alone are 37 readers.
3. `MAX_FIVE_HOUR=70 caffeinate -i zsh runs/codification/batch4/run_waves.sh runs/shared/run_m reading opus NAME...` (about 180,000 tokens per reader).
4. `uv run runs/mind/mind_list.py next`, and again after each round until it asks for nothing; then `select`.

## Coding

1. Set up the run or runs as `runs/medical/coding/split_works.py` does: neutral folder names (`run_a` to `run_n` are taken), works sorted by id, 20 of each half double-coded, old dossiers copied.
   A work in both lists is coded once.
2. The steps are those of `runs/medical/coding/handoff.md` (evidence, scope, split, `run_chain.sh`, settle), with `runs/shared/code/codify.py`.
3. The sheets already have the fields `psychiatric`, `psychological` and `mind_not_stated`, the professions and the techniques. They were tried on only six works about the mind
   (`runs/shared/run_a`), so a small trial first, as with the naturalists, is advisable. It is the curator's choice.
4. Batch 7 took about 1 million tokens per work: some 190 million for 188.

**Standing rules from the curator**
- Coders never see `lists.json`, `lists.md` or this file, and are never told that there are two lists or why a work was chosen.
- The rules are frozen while a run is being coded; doubts are written in the run's folder. A program fault goes to the curator.
- No new agents above 70% of the 5-hour limit. No coding is changed by hand.
- Decide the clear cases; bring the curator only the unclear ones, each with a line of plot and a recommendation.
- No analysis of the results, and no commit until the curator asks.
