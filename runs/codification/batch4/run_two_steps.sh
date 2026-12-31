#!/bin/zsh
# A stage with two coders and an adjudicator: run the coders, and only if every coder file passes the
# driver's check, render and run the adjudicators, and check them too. Ten agents at a time.
#   runs/codification/batch4/run_two_steps.sh RUN STAGE
# HOLD='tt1 tt2': works on hold; their agents are not run and their missing files do not stop the stage.
set -eu
cd /Users/jose/analyses/film_and_genetics
run=$1 stage=$2
export WAVE=${WAVE:-10}
hold=${HOLD:-none}
names() { jq -r --arg s $stage --arg r $1 --arg h $hold '($h | split(" ")) as $held
  | .agents[$s][] | select(.role == $r and all(.works[]; . as $w | $held | index($w) | not)) | .name' $run/state.json; }
# clean: the check ran to its last line, and every problem it lists is of a work on hold
clean() {
  local out; out=$(uv run code/codify.py check --run $run --stage $stage) || true
  print -r -- "$out"
  print -r -- "$out" | grep -q "files with problems$" || return 1
  ! print -r -- "$out" | grep -v "files with problems$" | grep -vqE "${hold// /|}"
}
runs/codification/batch4/run_waves.sh $run $stage opus $(names coder)
clean || { print "stopped: coder files with problems"; exit 1; }
uv run code/codify.py render --run $run --stage $stage --role adjudicator | tail -1
runs/codification/batch4/run_waves.sh $run $stage opus $(names adjudicator)
clean || { print "stopped: adjudicator files with problems"; exit 1; }
print "$stage: coders and adjudicators done and checked"
