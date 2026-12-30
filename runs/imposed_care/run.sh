#!/bin/zsh
# The pilot: both passes, two coders each, then the checks. Started again, it skips the coders already claimed.
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/imposed_care/pilot
agents=($run/coders/*(/N:t))
(( $#agents )) || { print "STOPPED: no readers found, run build.py first"; exit 1; }
runs/codification/batch4/run_waves.sh $run care opus $agents || { print "STOPPED: the wave runner"; exit 1; }
for a in $agents; do uv run runs/imposed_care/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
print "ALL DONE"
