#!/bin/zsh
# A stage with two coders and an adjudicator: run the coders, and only if every coder file passes the
# driver's check, render and run the adjudicators, and check them too.
#   runs/codification/batch3/main/run_two_steps.sh STAGE
set -eu
cd /Users/jose/analyses/film_and_genetics
run=runs/codification/batch3/main stage=$1
names() { jq -r --arg s $stage --arg r $1 '.agents[$s][] | select(.role == $r) | .name' $run/state.json; }
clean() { uv run code/codify.py check --run $run --stage $stage | tee /dev/stderr | grep -q "^0 files with problems" }
runs/codification/batch2/run_waves.sh $run $stage opus $(names coder)
clean || { print "stopped: coder files with problems"; exit 1; }
uv run code/codify.py render --run $run --stage $stage --role adjudicator | tail -1
runs/codification/batch2/run_waves.sh $run $stage opus $(names adjudicator)
clean || { print "stopped: adjudicator files with problems"; exit 1; }
print "$stage: coders and adjudicators done and checked"
