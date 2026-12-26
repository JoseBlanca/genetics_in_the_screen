#!/bin/zsh
# Take a trial run from its settled storylines to the derived values, one stage after another, and stop at the
# first stage with a failed agent or a file with problems. Stages already approved are skipped.
#   runs/shared/trial/run_chain.sh runs/shared/run_a
# RUNNER: the script that launches the agents, one per account (batch3/run_waves.sh, or batch4/run_waves.sh).
set -eu
cd /Users/jose/analyses/film_and_genetics
run=$1
export MAX_FIVE_HOUR=${MAX_FIVE_HOUR:-85}
code() { uv run runs/shared/code/codify.py $1 --run $run ${@:2} }
names() { jq -r --arg s $1 --arg r $2 '.agents[$s][]? | select(.role == $r) | .name' $run/state.json }
approved() { jq -e --arg s $1 '.approved[$s] != null' $run/state.json > /dev/null }
clean() { code check --stage $1 | tee /dev/stderr | grep -q "^0 files with problems" || { print "stopped: $1 has files with problems"; exit 1 } }
launch() {  # stage role
  local a=($(names $1 $2)); (( ${#a} )) || { print "$1: no $2"; return 0 }
  local model=($(jq -r --arg s $1 --arg r $2 '[.agents[$s][] | select(.role == $r) | .model] | unique[]' $run/state.json))
  (( ${#model} == 1 )) || { print "stopped: $1 has more than one model: $model"; exit 1 }
  print "== $(date +%H:%M) $1, $2: ${#a} agents, $model"
  ${RUNNER:-runs/codification/batch3/run_waves.sh} $run $1 $model $a >> $run/waves_$1.log 2>&1 || { print "stopped: an agent of $1 failed"; exit 1 }
}
approve() { code approve --stage $1 --note "checked by the program, $(date +%F)" | tail -1; print "== $(date +%H:%M) $1 approved" }
one() {  # a stage of coders only
  approved $1 && return 0
  code render --stage $1 | tail -1; launch $1 coder; clean $1; approve $1
}
two() {  # coders, then adjudicators
  approved $1 && return 0
  code render --stage $1 | tail -1; launch $1 coder; clean $1
  code render --stage $1 --role adjudicator | tail -1; launch $1 adjudicator; clean $1; approve $1
}
if ! approved split; then
  if [[ $(jq '.differ | length' $run/split/compare.json) != 0 ]]; then
    code render --stage split --role adjudicator | tail -1; launch split adjudicator
  fi
  clean split; approve split
fi
one facts; one tags
two conflicts; two judgements
code derive | tail -4
if ! approved tags_adj; then
  code tag-flags | tail -1; code render --stage tags_adj | tail -1; launch tags_adj adjudicator; clean tags_adj; approve tags_adj
fi
two practitioners; two warnings
code warnings-merge | tail -1
print "== $(date +%H:%M) $run: chain done"
