#!/bin/zsh
# One round: both coders of every batch in groups of 10, the checks, then the third readers. Started again, it skips the coders already claimed.
# runs/portrayals/run.sh pilot|main
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/portrayals/$1
wave() {
  runs/codification/batch4/run_waves.sh $run judge opus "$@" || { print "STOPPED: the wave runner"; exit 1; }
  for a in "$@"; do uv run runs/portrayals/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
}
agents=(); for b in $(jq -r 'keys[]' $run/batches.json); do agents+=($b-c1 $b-c2); done
for ((i = 1; i <= ${#agents}; i += 10)); do wave "${(@)agents[i,i+9]}"; done
uv run runs/portrayals/private/third.py $1 || exit 1
third=($run/coders/*-t[0-9][0-9](N:t))
(( ${#third} )) && wave $third
print "ALL DONE"
