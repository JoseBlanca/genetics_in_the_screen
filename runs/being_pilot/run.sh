#!/bin/zsh
# Every coder in waves of 5, below 70% of the 5-hour window (the wave runner waits by itself), then the check of each.
# Started again, it skips the coders already claimed.  runs/being_pilot/run.sh
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/being_pilot/main
agents=(${(f)"$(cat runs/being_pilot/agents.txt)"})
runs/codification/batch4/run_waves.sh $run being_pilot opus $agents || { print "STOPPED: the wave runner"; exit 1; }
failed=0
for a in $agents; do uv run runs/being_pilot/check.py $run/coders/$a > $run/logs/$a.check 2>&1 || { print "$a fails the check"; failed=1; }; done
(( failed )) && exit 1
print "ALL DONE"
