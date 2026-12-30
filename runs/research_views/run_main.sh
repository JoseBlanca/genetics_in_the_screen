#!/bin/zsh
# The main round readers, then the checks. Started again, it skips the readers already claimed. Usage: run.sh STAGE (try, read or third)
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/research_views/main stage=$1
agents=($run/coders/$stage-*(/N:t))
(( $#agents )) || { print "STOPPED: no readers found"; exit 1; }
runs/codification/batch4/run_waves.sh $run $stage opus $agents || { print "STOPPED: the wave runner"; exit 1; }
for a in $agents; do uv run runs/research_views/check_main.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
print "ALL DONE"
