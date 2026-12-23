# Hand-off: event coding of the remaining works (2026-12-23)

For a new Claude Code session, on another account, working in this project folder
(`/Users/jose/analyses/film_and_genetics`). You need nothing from earlier conversations. Read the project's
`CLAUDE.md` first.

## The task

The curator is grouping the stories of the project by plot trope. Each plot is written as a short sequence of events
(`ROLE verb ROLE`), and scripts then look for shared outlines. 80 works are coded. **Code the 95 works of
`remaining_works.csv` in batches `r01` to `r12`.** Do not code the 15 marked `waiting_units`: they have several
storylines, and the curator has not yet given a rule for them.

This is analysis only. Do not change the coder sheets, the prompts, `works/`, `results/` or the site.

## Files, all in `runs/plots/sequences/`

| File | What it is |
|---|---|
| `definitions.md`, `levels.csv`, `examples.md` | the rules, the terms, nine stories done by hand |
| `brief.md` | what each coder reads and follows, with the output format and the blindness rules |
| `check.py` | checks a coder's folder |
| `remaining_works.csv` | the works and their batch |
| `c1`-`c5`, `t1`, `t2`, `u1`-`u3` | the 80 codings already done; `d1`, `d2`, `e1` are second readings |

## Step 0: the maker rule, changed on 2026-12-23 at about 11:15

The curator approved it, and `definitions.md` section 3 (MADE) already has it: whoever does the making in the central
conflict is a MAKER, even if they were made or altered themselves. Before, a made being who made others stayed MADE.

- **A coder that read `definitions.md` before the change** worked under the old rule. Check its works for a made being
  who makes, copies, alters or breeds others in the central conflict, and have only those coded again.
- **Two finished works to code again** under the new rule, with a fresh coder: *Rupture* (tt4578118) and *Speed Grapher*
  (tt0805960). Write them in `x1/`, and leave the old files (`c3/`, `u3/`) as they are. The other works where a made being makes or
  alters someone have a single act, or one done to oneself, and stay.

## Step 1: launch the coders

One agent per batch, 8 works each (`r12` has 7). Create the folder first. Earlier batches took about 3 minutes and 100,000 to
115,000 tokens per agent, so about 1.3 million in all. They can run in parallel, or a few at a time if usage limits matter: a finished batch
stays valid. Use the same model for all batches if possible, and note which one it was (the 80 were coded in a Claude Opus 5.6 session). Prompt:

> You are a plot coder. Project folder: /Users/jose/analyses/film_and_genetics. Read runs/plots/sequences/brief.md and
> follow it exactly, including its section "Stay blind". Do not open any file in runs/plots/sequences/ that the brief
> does not name.
>
> Your folder (it exists, empty): runs/plots/sequences/r01/
> Your works: (the ids of the batch)
>
> Any temporary script goes in your own folder's subfolder `tmp/`, not in a shared scratch folder. If a check or a work cannot be completed, say so
> plainly in your final reply; do not work around it.

Do not tell a coder what the outlines are, which works are expected to be alike, or what other coders wrote.

## Step 2: check

- `uv run runs/plots/sequences/check.py runs/plots/sequences/r01` for each folder: every file present, 0 with problems.
- Read two or three codings per batch against their dossiers. The usual faults: an event the dossier does not state, two
  opponents sharing a role with nothing in `notes`, the ending left out.
- Second readings, to measure agreement: have one more agent code 8 works drawn at random from the 95, in a folder `s1`, blind to
  the first. In the pilot two readings agreed on 77% to 80% of the events.

## Step 3: report to the curator, and stop

Say what is coded, what failed, the agreement, and the terms that coders missed most often (each file's `missing`). Do not add terms or change rules: collect the
proposals. The analysis that follows (matching the outlines in `profiles.py`, the graph of parts, the trios) is a separate decision of the
curator.

- Agents never commit. Commit only when the curator asks, and put no work titles or rulings in a commit subject.
- Write to the curator in plain language: numbered decisions with a recommendation, and a line of plot for each example.

## Already tried: do not repeat

- **Deriving the events from the facts codings by script** (`from_facts.py`). On 24 unseen works it found 5 of 11 plots, with 8
  extra ones. Two readings by coders share 82% of the plots they find; the script and a coder share 26%. The facts leave out turns outside the genetics on purpose.
- **A separate pass marking the central character and the turning points** (`plot_fields.md`). Coders agreed well, but it did not
  help the script. The curator dropped it on 2026-12-23, and left the facts sheet as it is.
