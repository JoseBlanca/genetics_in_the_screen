#!/bin/zsh
# One round: both coders of every batch, the checks, the agreement, then the third readers. Started again, it skips the coders already claimed.
# runs/psychiatry_split/run.sh pilot|main
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/psychiatry_split/$1
wave() {
  runs/codification/batch4/run_waves.sh $run split opus "$@" || { print "STOPPED: the wave runner"; exit 1; }
  for a in "$@"; do uv run runs/psychiatry_split/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
}
agents=(); for b in $(jq -r 'keys[]' $run/batches.json); do agents+=(split-$b-c1 split-$b-c2); done
for ((i = 1; i <= ${#agents}; i += 10)); do wave "${(@)agents[i,i+9]}"; done
[[ -n $(print -l $run/coders/split-t*(N)) ]] || uv run runs/psychiatry_split/agree.py $1 || exit 1
third=($run/coders/split-t[0-9][0-9](N:t))
(( ${#third} )) && wave $third
print "ALL DONE"
