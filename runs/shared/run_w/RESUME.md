# Paused by the curator, 30 December 2026

Stopped cleanly on 30 Dec, 21:45, to update the computer; new coders were already on hold since 09:17, when the curator needed the tokens.
Done: scope, facts, tags, conflicts. Judgements: 20 of 76 first readers (batches 1 to 10), recorded in `launch.md`. The records of
b08-c2, b09 and b10 were written by the session from `logs/`, because the launcher was on hold when they finished.

**Do not restart until the curator says so.** Then, from the project folder, with the first account (stages and agents done are skipped):

    RUNNER=runs/codification/batch3/run_waves.sh MAX_FIVE_HOUR=85 caffeinate -i zsh runs/shared/trial/run_chain.sh runs/shared/run_w >> runs/shared/run_w/chain.log 2>&1

It is finished when the last line of `chain.log` says "chain done". Then: review the doubts, and settle `run_v` (without tt2209159), `run_x`
and `run_w` in `runs/shared/codings` (save first the old codings that are not in git). The rules are already merged in the shared sheets.

Waiting for the curator: the seven points of `run_v/doubts.md`; whether *Drop Dead Diva* "Surrogates" (tt2946002) stays; whether part of
the weekly limit is kept free; the list of works with thin evidence, still to be given ("Too thin" in `enrich/*/feedback.md`).
