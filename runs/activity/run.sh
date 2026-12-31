#!/bin/zsh
# Every coder, in groups of 10 (both coders of five batches): after each group, the format check and the agreement;
# stops when either fails. Started again, it skips the coders already claimed.  runs/activity/run.sh
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/activity/main
batches=(${(f)"$(jq -r 'keys[]' $run/batches.json)"})
for ((i = 1; i <= ${#batches}; i += 5)); do
  agents=(); for b in "${(@)batches[i,i+4]}"; do agents+=(activity-$b-c1 activity-$b-c2); done
  runs/codification/batch4/run_waves.sh $run activity opus $agents || { print "STOPPED: the wave runner"; exit 1; }
  for a in $agents; do uv run runs/activity/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
  uv run runs/activity/agree.py || { print "STOPPED: agreement"; exit 1; }
done
print "ALL DONE"
