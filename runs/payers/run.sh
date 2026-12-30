#!/bin/zsh
# The blind reading: one reader per batch, then the checks. Started again, it skips the readers already claimed.
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/payers/main
agents=($run/coders/*(/N:t))
(( $#agents )) || { print "STOPPED: no readers found, run build.py first"; exit 1; }
runs/codification/batch4/run_waves.sh $run payers opus $agents || { print "STOPPED: the wave runner"; exit 1; }
for a in $agents; do uv run runs/payers/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
print "ALL DONE"
