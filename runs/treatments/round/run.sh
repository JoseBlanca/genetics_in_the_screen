#!/bin/zsh
# One run: facts, third reader, settled list, portrayal, third reader. Every step is checked before the next.
#   runs/treatments/round/run.sh RUN MOST_TOKENS
# Before every group of ten agents it stops if a rule changed or a cost is unknown, or if the stage or the whole run is heading past MOST_TOKENS (cost.py).
# Started again, it skips the coders already done and the steps already built. A coder whose answers fail the check stops it: see "When something fails" in the plan.
set -u
cd /Users/jose/analyses/film_and_genetics
run=$1 most=$2 code=runs/treatments/round
runner=runs/codification/batch3/run_waves.sh
stop() { print "STOPPED: $1"; exit 1; }
rules() {
  local out=$(shasum -c $run/private/rules.sha 2>&1)
  (( $(print -r -- $out | grep -c ': OK$') == $(grep -c . $run/private/rules.sha) )) && [[ -s $run/private/rules.sha ]] && return
  print -r -- $out | grep -v ': OK$'
  stop "the rules changed, or no rules.sha"
}
build() { [[ -e $run/rendered/$1 ]] || uv run $code/build.py $run $1 || stop "building $1"; }
pass() {
  local agents=($run/coders/$1-*(N/:t)) group a
  (( $#agents )) || { print "$1: nobody needed"; return; }
  while (( $#agents )); do
    rules
    uv run $code/cost.py $run $most $1 2>&1 || stop "cost, before $1"
    group=($agents[1,10]); shift $#group agents
    MAX_FIVE_HOUR=70 MAX_WEEK=92 $runner $run $1 opus $group || stop "the wave runner, $1"
    rules
    for a in $group; do uv run $code/check.py $run/coders/$a || stop "$a fails the check"; done
  done
}
rules
build facts;       pass facts
build settlefacts; pass settlefacts
build view;        pass view
build settleview;  pass settleview
rules
uv run $code/build.py $run finish || stop "finish"
total=$(uv run $code/cost.py $run $most) || stop "cost at the end"
print "ALL DONE, $total tokens"
